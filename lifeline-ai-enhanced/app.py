from flask import (
    Flask,
    render_template,
    request,
    jsonify,
    send_file,
    redirect,
    url_for,
    session
)

import os
import json
import random
import uuid
import sqlite3
from datetime import datetime

import requests
import pandas as pd
import numpy as np

from dotenv import load_dotenv
from rag_chatbot import chat_response as rag_chat_response

from geopy.distance import geodesic

import google.generativeai as genai

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable,
    KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm, mm
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT

import qrcode

import openrouteservice

# ==========================================
# LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
OPENWEATHER_KEY = os.getenv("OPENWEATHER_API_KEY")
ORS_API_KEY = os.getenv("ORS_API_KEY")
SECRET_KEY = os.getenv("SECRET_KEY", "lifeline-secret")

print("GEMINI KEY LOADED:", bool(GEMINI_API_KEY))

# ==========================================
# GEMINI CONFIG
# ==========================================

if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

# ==========================================
# FLASK APP
# ==========================================

app = Flask(__name__)
app.secret_key = SECRET_KEY

# ==========================================
# ORS CLIENT
# ==========================================

ors_client = None

if ORS_API_KEY:
    try:
        ors_client = openrouteservice.Client(key=ORS_API_KEY)
    except:
        ors_client = None

# ==========================================
# DATABASE
# ==========================================

DB_NAME = "lifeline.db"


def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():

    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS emergency_cases(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        sos_id TEXT,
        patient_name TEXT,
        emergency_type TEXT,
        priority TEXT,
        hospital TEXT,
        latitude REAL,
        longitude REAL,
        created_at TEXT
    )
    """)

    conn.commit()
    conn.close()


init_db()

# ==========================================
# SOS ID GENERATOR
# ==========================================

def generate_sos_id():
    return "SOS-" + uuid.uuid4().hex[:8].upper()

# ==========================================
# PRIORITY ENGINE
# ==========================================

def calculate_priority(emergency):

    emergency = emergency.lower()

    if "heart" in emergency:
        return "CRITICAL"

    if "stroke" in emergency:
        return "CRITICAL"

    if "accident" in emergency:
        return "HIGH"

    if "burn" in emergency:
        return "HIGH"

    if "poison" in emergency:
        return "HIGH"

    return "MEDIUM"

# ==========================================
# SURVIVAL PREDICTION
# ==========================================

def survival_score(priority):

    mapping = {
        "CRITICAL": random.randint(60, 85),
        "HIGH": random.randint(75, 92),
        "MEDIUM": random.randint(88, 98)
    }

    return mapping.get(priority, 90)

# ==========================================
# WEATHER API
# ==========================================

def get_weather(lat, lon):

    if not OPENWEATHER_KEY:
        return {
            "temperature": 30,
            "humidity": 65,
            "condition": "Clear"
        }

    try:

        url = (
            f"https://api.openweathermap.org/data/2.5/weather"
            f"?lat={lat}&lon={lon}"
            f"&appid={OPENWEATHER_KEY}"
            f"&units=metric"
        )

        response = requests.get(url, timeout=10)

        data = response.json()

        return {
            "temperature": round(data["main"]["temp"]),
            "humidity": data["main"]["humidity"],
            "condition": data["weather"][0]["main"]
        }

    except Exception:

        return {
            "temperature": 30,
            "humidity": 65,
            "condition": "Unknown"
        }

# ==========================================
# GEMINI AI COPILOT
# ==========================================

def get_ai_guidance(emergency):

    if not GEMINI_API_KEY:

        return [
            "Stay calm.",
            "Share location with responders.",
            "Monitor patient breathing.",
            "Keep emergency access clear."
        ]

    try:

        model = genai.GenerativeModel("gemini-2.0-flash")

        prompt = f"""
        Emergency: {emergency}

        Give 5 short emergency response steps.
        """

        response = model.generate_content(prompt)

        lines = response.text.split("\n")

        cleaned = []

        for item in lines:
            item = item.strip()
            if item:
                cleaned.append(item)

        return cleaned[:5]

    except:

        return [
            "Stay calm.",
            "Call emergency services.",
            "Monitor patient condition."
        ]
# ==========================================
# HOSPITAL DATA ENGINE
# ==========================================

def get_mock_hospitals(lat, lon):

    hospitals = [

        {
            "name": "Apollo Hospital",
            "lat": lat + 0.02,
            "lon": lon + 0.02,
            "beds": random.randint(80, 300),
            "rating": 4.8
        },

        {
            "name": "Yashoda Hospital",
            "lat": lat + 0.01,
            "lon": lon + 0.01,
            "beds": random.randint(50, 250),
            "rating": 4.7
        },

        {
            "name": "Care Hospital",
            "lat": lat + 0.03,
            "lon": lon + 0.015,
            "beds": random.randint(100, 400),
            "rating": 4.6
        },

        {
            "name": "AIG Hospital",
            "lat": lat + 0.04,
            "lon": lon + 0.02,
            "beds": random.randint(120, 350),
            "rating": 4.9
        }
    ]

    ranked = []

    for hospital in hospitals:

        distance = geodesic(
            (lat, lon),
            (hospital["lat"], hospital["lon"])
        ).km

        score = round(
            (hospital["rating"] * 20)
            +
            (hospital["beds"] * 0.1)
            -
            distance
        )

        hospital["distance"] = round(distance, 2)
        hospital["score"] = score

        ranked.append(hospital)

    ranked.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return ranked

# ==========================================
# ROUTE CALCULATOR
# ==========================================

def get_route(
    user_lat,
    user_lon,
    hospital_lat,
    hospital_lon
):

    if not ors_client:
        return {
            "distance": 8.5,
            "duration": 14
        }

    try:

        coords = [
            [user_lon, user_lat],
            [hospital_lon, hospital_lat]
        ]

        route = ors_client.directions(
            coordinates=coords,
            profile='driving-car'
        )

        summary = route["routes"][0]["summary"]

        return {
            "distance":
                round(
                    summary["distance"] / 1000,
                    2
                ),

            "duration":
                round(
                    summary["duration"] / 60
                )
        }

    except:

        return {
            "distance": 8.5,
            "duration": 14
        }

# ==========================================
# LOCATION NAME
# ==========================================

def get_location_name(lat, lon):

    try:

        url = (
            "https://nominatim.openstreetmap.org/reverse"
        )

        params = {
            "lat": lat,
            "lon": lon,
            "format": "json"
        }

        response = requests.get(
            url,
            params=params,
            headers={
                "User-Agent": "LifeLineAI"
            }
        )

        data = response.json()

        return data.get(
            "display_name",
            "Unknown Location"
        )

    except:

        return "Unknown Location"

# ==========================================
# DRONE ETA
# ==========================================

def drone_eta(priority):

    if priority == "CRITICAL":
        return random.randint(3, 5)

    if priority == "HIGH":
        return random.randint(5, 8)

    return random.randint(8, 12)

# ==========================================
# PDF REPORT
# ==========================================

# ==========================================
# PRIORITY COLOR MAP
# ==========================================
PRIORITY_COLORS = {
    "CRITICAL": colors.HexColor("#dc2626"),
    "HIGH": colors.HexColor("#ea580c"),
    "MEDIUM": colors.HexColor("#d97706"),
}

def generate_pdf(case_data):

    os.makedirs("reports", exist_ok=True)

    pdf_path = f"reports/{case_data['sos_id']}.pdf"

    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=A4,
        rightMargin=1.5*cm,
        leftMargin=1.5*cm,
        topMargin=1.5*cm,
        bottomMargin=1.5*cm
    )

    styles = getSampleStyleSheet()
    W, H = A4

    RED = colors.HexColor("#dc2626")
    DARK = colors.HexColor("#0f172a")
    GRAY = colors.HexColor("#64748b")
    LIGHT = colors.HexColor("#f1f5f9")
    WHITE = colors.white
    priority_color = PRIORITY_COLORS.get(
        case_data.get("priority", "MEDIUM"), RED
    )

    # ---- Custom styles ----
    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Normal"],
        fontSize=22,
        textColor=WHITE,
        fontName="Helvetica-Bold",
        alignment=TA_CENTER,
        spaceAfter=4,
    )
    sub_style = ParagraphStyle(
        "SubTitle",
        parent=styles["Normal"],
        fontSize=10,
        textColor=colors.HexColor("#fca5a5"),
        fontName="Helvetica",
        alignment=TA_CENTER,
    )
    section_title_style = ParagraphStyle(
        "SectionTitle",
        parent=styles["Normal"],
        fontSize=11,
        textColor=RED,
        fontName="Helvetica-Bold",
        spaceBefore=10,
        spaceAfter=4,
    )
    field_label = ParagraphStyle(
        "FieldLabel",
        parent=styles["Normal"],
        fontSize=8,
        textColor=GRAY,
        fontName="Helvetica-Bold",
        spaceAfter=1,
    )
    field_value = ParagraphStyle(
        "FieldValue",
        parent=styles["Normal"],
        fontSize=11,
        textColor=DARK,
        fontName="Helvetica",
        spaceAfter=6,
    )
    step_style = ParagraphStyle(
        "StepStyle",
        parent=styles["Normal"],
        fontSize=9,
        textColor=DARK,
        fontName="Helvetica",
        leftIndent=6,
        spaceAfter=3,
    )
    footer_style = ParagraphStyle(
        "FooterStyle",
        parent=styles["Normal"],
        fontSize=8,
        textColor=GRAY,
        fontName="Helvetica",
        alignment=TA_CENTER,
    )

    elements = []

    # ========================================
    # HEADER BANNER
    # ========================================
    header_table = Table(
        [[
            Paragraph("🚨 LifeLine AI", title_style),
            Paragraph("EMERGENCY RESPONSE REPORT", sub_style),
        ]],
        colWidths=[8*cm, None]
    )
    header_table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), RED),
        ("PADDING", (0,0), (-1,-1), 14),
        ("SPAN", (0,0), (0,0)),
        ("SPAN", (1,0), (1,0)),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
        ("ALIGN", (0,0), (0,0), "LEFT"),
        ("ALIGN", (1,0), (1,0), "RIGHT"),
        ("ROUNDEDCORNERS", [6, 6, 6, 6]),
    ]))
    elements.append(header_table)
    elements.append(Spacer(1, 10))

    # ========================================
    # SOS ID + PRIORITY BADGE ROW
    # ========================================
    sos_text = Paragraph(
        f"<b>Case ID: {case_data['sos_id']}</b>",
        ParagraphStyle("sosid", parent=styles["Normal"],
            fontSize=13, textColor=DARK, fontName="Helvetica-Bold")
    )
    priority_val = case_data.get("priority", "MEDIUM")
    priority_badge = Paragraph(
        f"<b>{priority_val}</b>",
        ParagraphStyle("badge", parent=styles["Normal"],
            fontSize=12, textColor=WHITE, fontName="Helvetica-Bold",
            alignment=TA_CENTER)
    )
    timestamp_text = Paragraph(
        f"Generated: {datetime.now().strftime('%d %b %Y, %H:%M:%S')}",
        ParagraphStyle("ts", parent=styles["Normal"],
            fontSize=8, textColor=GRAY, fontName="Helvetica")
    )

    id_table = Table(
        [[sos_text, priority_badge]],
        colWidths=[None, 4*cm]
    )
    id_table.setStyle(TableStyle([
        ("BACKGROUND", (1,0), (1,0), priority_color),
        ("PADDING", (0,0), (-1,-1), 8),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
        ("BOX", (0,0), (-1,-1), 0.5, colors.HexColor("#e2e8f0")),
        ("BACKGROUND", (0,0), (0,0), LIGHT),
        ("ROUNDEDCORNERS", [4, 4, 4, 4]),
    ]))
    elements.append(id_table)
    elements.append(timestamp_text)
    elements.append(Spacer(1, 8))

    # ========================================
    # PATIENT INFORMATION SECTION
    # ========================================
    elements.append(Paragraph("PATIENT INFORMATION", section_title_style))
    elements.append(HRFlowable(width="100%", thickness=1, color=RED, spaceAfter=6))

    patient_data = [
        ["Patient Name", "Emergency Type"],
        [
            Paragraph(case_data.get("name", "Unknown"), field_value),
            Paragraph(case_data.get("emergency", "General"), field_value)
        ],
    ]
    patient_table = Table(patient_data, colWidths=[None, None])
    patient_table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), DARK),
        ("TEXTCOLOR", (0,0), (-1,0), WHITE),
        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTSIZE", (0,0), (-1,0), 8),
        ("PADDING", (0,0), (-1,-1), 8),
        ("GRID", (0,0), (-1,-1), 0.5, colors.HexColor("#e2e8f0")),
        ("BACKGROUND", (0,1), (-1,-1), LIGHT),
    ]))
    elements.append(patient_table)
    elements.append(Spacer(1, 8))

    # ========================================
    # TRIAGE METRICS
    # ========================================
    elements.append(Paragraph("TRIAGE ASSESSMENT", section_title_style))
    elements.append(HRFlowable(width="100%", thickness=1, color=RED, spaceAfter=6))

    survival = case_data.get("survival_score", 90)
    drone = case_data.get("drone_eta", 7)

    metric_data = [
        ["Priority Level", "Survival Probability", "Drone ETA", "Response Status"],
        [
            Paragraph(f"<b>{priority_val}</b>",
                ParagraphStyle("mv", parent=styles["Normal"],
                    fontSize=14, textColor=priority_color, fontName="Helvetica-Bold", alignment=TA_CENTER)),
            Paragraph(f"<b>{survival}%</b>",
                ParagraphStyle("mv", parent=styles["Normal"],
                    fontSize=14, textColor=colors.HexColor("#16a34a"), fontName="Helvetica-Bold", alignment=TA_CENTER)),
            Paragraph(f"<b>{drone} min</b>",
                ParagraphStyle("mv", parent=styles["Normal"],
                    fontSize=14, textColor=colors.HexColor("#2563eb"), fontName="Helvetica-Bold", alignment=TA_CENTER)),
            Paragraph("<b>ACTIVE</b>",
                ParagraphStyle("mv", parent=styles["Normal"],
                    fontSize=12, textColor=colors.HexColor("#16a34a"), fontName="Helvetica-Bold", alignment=TA_CENTER)),
        ]
    ]
    metric_table = Table(metric_data, colWidths=[None, None, None, None])
    metric_table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), DARK),
        ("TEXTCOLOR", (0,0), (-1,0), WHITE),
        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTSIZE", (0,0), (-1,0), 8),
        ("PADDING", (0,0), (-1,-1), 10),
        ("GRID", (0,0), (-1,-1), 0.5, colors.HexColor("#e2e8f0")),
        ("BACKGROUND", (0,1), (-1,-1), WHITE),
        ("ALIGN", (0,0), (-1,-1), "CENTER"),
    ]))
    elements.append(metric_table)
    elements.append(Spacer(1, 8))

    # ========================================
    # HOSPITAL & ROUTE
    # ========================================
    elements.append(Paragraph("HOSPITAL ASSIGNMENT", section_title_style))
    elements.append(HRFlowable(width="100%", thickness=1, color=RED, spaceAfter=6))

    hospital_name = case_data.get("hospital", "Nearest Hospital")
    route_distance = case_data.get("route_distance", "--")
    route_duration = case_data.get("route_duration", "--")
    weather_temp = case_data.get("weather_temp", "--")
    weather_cond = case_data.get("weather_condition", "--")

    hosp_data = [
        ["Assigned Hospital", "Route Distance", "ETA", "Weather"],
        [
            Paragraph(hospital_name, field_value),
            Paragraph(f"{route_distance} km", field_value),
            Paragraph(f"{route_duration} min", field_value),
            Paragraph(f"{weather_temp}°C | {weather_cond}", field_value),
        ]
    ]
    hosp_table = Table(hosp_data, colWidths=[None, None, None, None])
    hosp_table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), DARK),
        ("TEXTCOLOR", (0,0), (-1,0), WHITE),
        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTSIZE", (0,0), (-1,0), 8),
        ("PADDING", (0,0), (-1,-1), 8),
        ("GRID", (0,0), (-1,-1), 0.5, colors.HexColor("#e2e8f0")),
        ("BACKGROUND", (0,1), (-1,-1), LIGHT),
    ]))
    elements.append(hosp_table)
    elements.append(Spacer(1, 8))

    # ========================================
    # AI RESPONSE STEPS
    # ========================================
    ai_steps = case_data.get("ai_steps", [])
    if ai_steps:
        elements.append(Paragraph("AI EMERGENCY GUIDANCE", section_title_style))
        elements.append(HRFlowable(width="100%", thickness=1, color=RED, spaceAfter=6))

        step_rows = []
        for i, step in enumerate(ai_steps, 1):
            step_rows.append([
                Paragraph(f"{i}",
                    ParagraphStyle("stepnum", parent=styles["Normal"],
                        fontSize=10, textColor=WHITE, fontName="Helvetica-Bold",
                        alignment=TA_CENTER)),
                Paragraph(str(step), step_style)
            ])

        if step_rows:
            step_table = Table(step_rows, colWidths=[0.7*cm, None])
            step_style_list = [
                ("PADDING", (0,0), (-1,-1), 5),
                ("VALIGN", (0,0), (-1,-1), "TOP"),
                ("GRID", (0,0), (-1,-1), 0.3, colors.HexColor("#e2e8f0")),
            ]
            for i in range(len(step_rows)):
                bg = RED if i % 2 == 0 else colors.HexColor("#991b1b")
                step_style_list.append(("BACKGROUND", (0,i), (0,i), bg))
                step_style_list.append(("BACKGROUND", (1,i), (1,i),
                    LIGHT if i % 2 == 0 else WHITE))
            step_table.setStyle(TableStyle(step_style_list))
            elements.append(step_table)
        elements.append(Spacer(1, 8))

    # ========================================
    # IMPORTANT CONTACTS BOX
    # ========================================
    elements.append(Paragraph("EMERGENCY CONTACTS", section_title_style))
    elements.append(HRFlowable(width="100%", thickness=1, color=RED, spaceAfter=6))

    contacts = [
        ["Service", "Number", "Available"],
        ["Ambulance (108)", "108", "24/7 Free"],
        ["Universal Emergency", "112", "24/7"],
        ["Poison Control", "1066", "24/7"],
        ["Health Helpline", "104", "24/7"],
    ]
    cont_table = Table(contacts, colWidths=[None, 3*cm, 3*cm])
    cont_table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), DARK),
        ("TEXTCOLOR", (0,0), (-1,0), WHITE),
        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTSIZE", (0,0), (-1,0), 8),
        ("PADDING", (0,0), (-1,-1), 7),
        ("GRID", (0,0), (-1,-1), 0.5, colors.HexColor("#e2e8f0")),
        ("BACKGROUND", (0,1), (-1,-1), LIGHT),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [LIGHT, WHITE]),
        ("FONTNAME", (1,1), (1,-1), "Helvetica-Bold"),
        ("TEXTCOLOR", (1,1), (1,-1), RED),
    ]))
    elements.append(cont_table)
    elements.append(Spacer(1, 12))

    # ========================================
    # FOOTER
    # ========================================
    elements.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#e2e8f0"), spaceAfter=6))
    elements.append(Paragraph(
        "LifeLine AI | India Emergency Intelligence Platform | lifeline.ai",
        footer_style
    ))
    elements.append(Paragraph(
        f"Document ID: {case_data['sos_id']} | Confidential Medical Record",
        footer_style
    ))

    doc.build(elements)
    return pdf_path

# ==========================================
# QR CODE
# ==========================================

def generate_qr(case_data):

    os.makedirs(
        "static/qr",
        exist_ok=True
    )

    qr_path = (
        f"static/qr/{case_data['sos_id']}.png"
    )

    # Build rich QR data string for medical responders
    lines = [
        "LIFELINE AI EMERGENCY",
        "SOS ID: " + case_data['sos_id'],
        "Patient: " + case_data['name'],
        "Emergency: " + case_data['emergency'],
        "Priority: " + case_data['priority'],
        "Hospital: " + case_data['hospital'],
        "Call: 108",
        "Platform: LifeLine AI",
    ]
    qr_text = chr(10).join(lines)

    qr = qrcode.QRCode(
        version=2,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=8,
        border=4,
    )
    qr.add_data(qr_text)
    qr.make(fit=True)

    img = qr.make_image(
        fill_color="#dc2626",
        back_color="white"
    )
    img.save(qr_path)

    return qr_path

# ==========================================
# SAVE EMERGENCY
# ==========================================

def save_case(
    sos_id,
    patient,
    emergency,
    priority,
    hospital,
    lat,
    lon
):

    conn = get_db()

    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO emergency_cases(
        sos_id,
        patient_name,
        emergency_type,
        priority,
        hospital,
        latitude,
        longitude,
        created_at
        )
        VALUES(?,?,?,?,?,?,?,?)
        """,
        (
            sos_id,
            patient,
            emergency,
            priority,
            hospital,
            lat,
            lon,
            str(datetime.now())
        )
    )

    conn.commit()
    conn.close()

# ==========================================
# ANALYTICS ENGINE
# ==========================================

def analytics_data():

    conn = get_db()

    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM emergency_cases"
    )

    rows = cur.fetchall()

    conn.close()

    total = len(rows)

    heart = len(
        [
            x for x in rows
            if "heart"
            in x["emergency_type"].lower()
        ]
    )

    stroke = len(
        [
            x for x in rows
            if "stroke"
            in x["emergency_type"].lower()
        ]
    )

    accident = len(
        [
            x for x in rows
            if "accident"
            in x["emergency_type"].lower()
        ]
    )

    return {
        "total": total,
        "heart": heart,
        "stroke": stroke,
        "accident": accident,
        "recent": rows[-10:]
    }

# ==========================================
# HOME PAGE
# ==========================================

@app.route("/")
def home():
    return render_template("index.html")

# ==========================================
# EMERGENCY PREDICTION
# ==========================================

@app.route("/predict", methods=["POST"])
def predict():

    name = request.form.get(
        "name",
        "Unknown"
    )

    emergency = request.form.get(
        "emergency",
        "General Emergency"
    )

    try:
        lat = float(
            request.form.get("latitude", 17.3850)
        )

        lon = float(
            request.form.get("longitude", 78.4867)
        )

    except:
        lat = 17.3850
        lon = 78.4867

    sos_id = generate_sos_id()

    priority = calculate_priority(
        emergency
    )

    survival = survival_score(
        priority
    )

    weather = get_weather(
        lat,
        lon
    )

    hospitals = get_mock_hospitals(
        lat,
        lon
    )

    best_hospital = hospitals[0]

    route_info = get_route(
        lat,
        lon,
        best_hospital["lat"],
        best_hospital["lon"]
    )

    location_name = get_location_name(
        lat,
        lon
    )

    drone_time = drone_eta(
        priority
    )

    ai_steps = get_ai_guidance(
        emergency
    )

    save_case(
        sos_id,
        name,
        emergency,
        priority,
        best_hospital["name"],
        lat,
        lon
    )

    case_data = {

        "sos_id": sos_id,
        "name": name,
        "emergency": emergency,
        "priority": priority,
        "hospital": best_hospital["name"],
        "survival_score": survival,
        "drone_eta": drone_time,
        "route_distance": route_info.get("distance", "--"),
        "route_duration": route_info.get("duration", "--"),
        "weather_temp": weather.get("temperature", "--"),
        "weather_condition": weather.get("condition", "--"),
        "ai_steps": ai_steps,
        "location": location_name[:80] if location_name else "--"

    }

    generate_pdf(case_data)

    generate_qr(case_data)

    return render_template(
        "result.html",

        sos_id=sos_id,

        name=name,

        emergency=emergency,

        priority=priority,

        survival_score=survival,

        weather=weather,

        hospitals=hospitals,

        hospital=best_hospital,

        route=route_info,

        location_name=location_name,

        drone_eta=drone_time,

        ai_steps=ai_steps,

        user_lat=lat,

        user_lon=lon
    )

# ==========================================
# DOWNLOAD PDF REPORT
# ==========================================

@app.route("/download-report/<sos_id>")
def download_report(sos_id):

    pdf_path = (
        f"reports/{sos_id}.pdf"
    )

    if os.path.exists(pdf_path):

        return send_file(
            pdf_path,
            as_attachment=True
        )

    return "Report Not Found"

# ==========================================
# DASHBOARD
# ==========================================

@app.route("/dashboard")
def dashboard():

    data = analytics_data()

    return render_template(
        "dashboard.html",

        total_cases=data["total"],

        heart_attacks=data["heart"],

        accidents=data["accident"],

        strokes=data["stroke"],

        recent_cases=data["recent"]
    )

# ==========================================
# ANALYTICS PAGE
# ==========================================

@app.route("/analytics")
def analytics():

    data = analytics_data()

    return render_template(
        "analytics.html",

        total_cases=data["total"],

        heart_attacks=data["heart"],

        accidents=data["accident"],

        strokes=data["stroke"],

        recent_cases=data["recent"]
    )

# ==========================================
# LIVE METRICS API
# ==========================================

@app.route("/api/live-stats")
def live_stats():

    data = analytics_data()

    return jsonify({

        "total_cases":
            data["total"],

        "heart_attacks":
            data["heart"],

        "accidents":
            data["accident"],

        "strokes":
            data["stroke"],

        "active_ambulances":
            random.randint(
                1000,
                3500
            ),

        "response_efficiency":
            random.randint(
                88,
                99
            )
    })

# ==========================================
# CHART API
# ==========================================

@app.route("/api/chart-data")
def chart_data():

    return jsonify({

        "labels": [
            "Heart",
            "Stroke",
            "Accident",
            "Burn",
            "Poison",
            "General"
        ],

        "values": [

            random.randint(100, 250),

            random.randint(50, 180),

            random.randint(200, 450),

            random.randint(20, 100),

            random.randint(10, 70),

            random.randint(50, 200)

        ]
    })

# ==========================================
# GEMINI CHAT API
# ==========================================

@app.route(
    "/api/copilot",
    methods=["POST"]
)
def ai_copilot():

    data = request.json

    user_message = data.get(
        "message",
        ""
    )

    # Try Gemini first, fall back to RAG chatbot
    if GEMINI_API_KEY:
        try:
            model = genai.GenerativeModel(
                "gemini-2.0-flash"
            )
            prompt = f"""
            You are LifeLine AI Emergency Assistant.
            Answer clearly and helpfully.
            If emergency, always mention to call 108.

            User Query: {user_message}

            Provide emergency guidance in simple language.
            """
            response = model.generate_content(prompt)
            return jsonify({"response": response.text})
        except Exception as e:
            print(f"Gemini failed: {e}, falling back to RAG")

    # RAG chatbot fallback (always works, no API key needed)
    try:
        rag_reply = rag_chat_response(user_message)
        return jsonify({"response": rag_reply})
    except Exception as e:
        print(e)
        return jsonify({
            "response": "For emergencies call 108. Ask me about first aid, symptoms, or emergency procedures."
        })


@app.route("/api/rag-chat", methods=["POST"])
def rag_chat_endpoint():
    """Direct RAG chatbot endpoint - always works without any API key."""
    data = request.json
    user_message = data.get("message", "")
    try:
        reply = rag_chat_response(user_message)
        return jsonify({"response": reply, "source": "rag"})
    except Exception as e:
        return jsonify({"response": "For emergencies call 108.", "source": "fallback"})

# ==========================================
# ADMIN LOGIN
# ==========================================

@app.route(
    "/admin/login",
    methods=["GET", "POST"]
)
def admin_login():

    if request.method == "POST":

        username = request.form.get(
            "username"
        )

        password = request.form.get(
            "password"
        )

        if (
            username == "admin"
            and
            password == "lifeline123"
        ):

            session["admin"] = True

            return redirect(
                url_for(
                    "admin_panel"
                )
            )

    return """
    <h2>Admin Login</h2>

    <form method='POST'>

    <input
    name='username'
    placeholder='Username'>

    <br><br>

    <input
    name='password'
    type='password'
    placeholder='Password'>

    <br><br>

    <button>
    Login
    </button>

    </form>
    """

# ==========================================
# ADMIN PANEL
# ==========================================

@app.route("/admin")
def admin_panel():

    if not session.get("admin"):

        return redirect(
            url_for(
                "admin_login"
            )
        )

    conn = get_db()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT *
        FROM emergency_cases
        ORDER BY id DESC
        """
    )

    cases = cur.fetchall()

    conn.close()

    html_parts = [
        "<h1>\n",
        "LifeLine AI Admin Panel\n",
        "</h1>\n\n",
        "<table border='1' cellpadding='10'>\n\n",
        "<tr>\n",
        "<th>SOS</th>\n",
        "<th>Patient</th>\n",
        "<th>Emergency</th>\n",
        "<th>Priority</th>\n",
        "<th>Hospital</th>\n",
        "</tr>\n",
    ]

    for case in cases:
        html_parts.append(
            "<tr>\n"
            f"<td>{case['sos_id']}</td>\n"
            f"<td>{case['patient_name']}</td>\n"
            f"<td>{case['emergency_type']}</td>\n"
            f"<td>{case['priority']}</td>\n"
            f"<td>{case['hospital']}</td>\n"
            "</tr>\n"
        )

    html_parts.append("</table>")

    return "".join(html_parts)

# ==========================================
# HEALTH CHECK
# ==========================================

@app.route("/health")
def health():

    return jsonify({

        "status": "running",

        "platform":
            "LifeLine AI",

        "timestamp":
            str(datetime.now())

    })

# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
@app.route("/hospitals")
def hospitals():
    return render_template("hospitals.html")

@app.route("/ambulances")
def ambulances():
    return render_template("ambulances.html")

@app.route("/settings")
def settings():
    return render_template("settings.html")
@app.route("/test-gemini")
def test_gemini():
    try:
        model = genai.GenerativeModel("gemini-pro")
        response = model.generate_content("Say hello")
        return response.text
    except Exception as e:
        return str(e)