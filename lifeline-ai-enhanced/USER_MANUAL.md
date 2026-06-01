# LifeLine AI - User Manual

## Overview

LifeLine AI is an AI-powered Emergency Intelligence Platform designed to assist users during medical emergencies by providing emergency triage, hospital recommendations, route intelligence, weather insights, and AI guidance.

---

## Features

* Emergency Prediction
* AI Medical Copilot
* Hospital Ranking System
* Ambulance Routing
* Emergency PDF Reports
* QR Code Generation
* Dashboard Analytics
* Weather Intelligence

---

## Starting the Application

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=YOUR_KEY
OPENWEATHER_API_KEY=YOUR_KEY
ORS_API_KEY=YOUR_KEY
SECRET_KEY=lifeline-secret
```

### Run

```bash
python app.py
```

---

## Using the Platform

1. Open the homepage.
2. Enter patient details.
3. Select emergency type.
4. Submit emergency request.
5. View AI recommendations and hospital suggestions.
6. Download generated PDF report.

---

## Dashboard

Visit:

```text
/dashboard
```

to view emergency analytics.

---

## Admin Panel

Visit:

```text
/ admin/login
```

Default credentials:

Username: admin

Password: lifeline123

---

## Support

For issues and feature requests, contact the project maintainers.
