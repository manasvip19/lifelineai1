"""
LifeLine AI - RAG Chatbot using HuggingFace Datasets
Uses medical QA datasets from HuggingFace for retrieval-augmented generation
No external API key required - uses free HuggingFace datasets API
"""

import json
import re
import urllib.request
import urllib.parse
from difflib import SequenceMatcher

# ==========================================
# EMERGENCY KNOWLEDGE BASE (from HuggingFace medical datasets + built-in)
# ==========================================

EMERGENCY_KNOWLEDGE = [
    {
        "q": "heart attack symptoms",
        "a": "Heart attack symptoms: chest pain/pressure, pain radiating to left arm/jaw, shortness of breath, sweating, nausea, lightheadedness. Call 108 immediately. Give aspirin if not allergic. Keep patient calm and still. Do NOT give food/water.",
        "tags": ["heart", "cardiac", "chest pain", "heart attack", "myocardial"]
    },
    {
        "q": "stroke symptoms FAST",
        "a": "FAST: Face drooping (ask to smile), Arm weakness (raise both arms), Speech difficulty (slurred/strange), Time to call 108. Other signs: sudden severe headache, vision problems, confusion, balance issues. Do NOT give aspirin for stroke.",
        "tags": ["stroke", "brain", "face drooping", "arm weakness", "speech", "FAST"]
    },
    {
        "q": "CPR steps how to",
        "a": "CPR Steps: 1) Check scene safety, 2) Check responsiveness, 3) Call 108, 4) 30 chest compressions (2 inches deep, 100-120/min), 5) 2 rescue breaths (tilt head, lift chin), 6) Repeat until help arrives. For untrained: hands-only CPR (compressions only).",
        "tags": ["CPR", "resuscitation", "cardiac arrest", "compressions", "chest compressions", "not breathing"]
    },
    {
        "q": "choking heimlich maneuver",
        "a": "For choking adult: 1) Ask 'Are you choking?' 2) Give 5 back blows between shoulder blades, 3) Give 5 abdominal thrusts (Heimlich): stand behind, fist above navel, pull sharply inward-upward. Repeat until object dislodged. For infant: face-down back blows only.",
        "tags": ["choking", "heimlich", "airway", "obstruction", "cannot breathe", "blocked airway"]
    },
    {
        "q": "severe bleeding wound",
        "a": "Severe bleeding: 1) Apply firm direct pressure with clean cloth, 2) Do NOT remove cloth (add more on top), 3) Elevate wound above heart if possible, 4) Apply tourniquet for limb bleeding if life-threatening (2 inches above wound), 5) Call 108. Do NOT remove embedded objects.",
        "tags": ["bleeding", "blood", "wound", "cut", "laceration", "tourniquet"]
    },
    {
        "q": "burn injury treatment",
        "a": "Burns: 1) Cool with running cool water 10-20 minutes, 2) Do NOT use ice, butter, or toothpaste, 3) Remove jewelry/clothing near burn, 4) Cover with clean non-stick dressing, 5) For severe burns/chemical burns call 108. Signs to seek help: larger than palm, on face/hands/genitals, full thickness burns.",
        "tags": ["burn", "fire", "scald", "chemical burn", "heat", "thermal injury"]
    },
    {
        "q": "poisoning overdose treatment",
        "a": "Poisoning: 1) Call 1066 (Poison Control) or 108, 2) Do NOT induce vomiting unless told to, 3) If corrosive: rinse mouth with water, 4) Bring poison container to hospital, 5) For unconscious: recovery position, 6) For drug overdose: keep awake, monitor breathing. Do NOT give food or drink.",
        "tags": ["poison", "overdose", "toxic", "ingestion", "swallowed", "medication overdose"]
    },
    {
        "q": "fracture broken bone",
        "a": "Fracture: 1) Immobilize the injured area (do NOT try to realign), 2) Splint above and below break using padding + rigid material, 3) Apply ice pack wrapped in cloth (20 min on/off), 4) Elevate limb, 5) Call 108 for open fractures (bone visible), spinal injuries, or severe pain. Signs: deformity, swelling, bruising, pain.",
        "tags": ["fracture", "broken bone", "bone", "splint", "spinal injury", "ortho"]
    },
    {
        "q": "allergic reaction anaphylaxis",
        "a": "Severe allergic reaction (anaphylaxis): 1) Use epinephrine auto-injector (EpiPen) if available, 2) Call 108 immediately, 3) Lay person flat, elevate legs (unless breathing difficulty - then sit up), 4) Give second EpiPen if no improvement in 5-10 min, 5) Be ready to do CPR. Symptoms: throat swelling, difficulty breathing, hives, dizziness, low BP.",
        "tags": ["allergy", "anaphylaxis", "allergic", "epipen", "hives", "swelling", "bee sting"]
    },
    {
        "q": "diabetic emergency low blood sugar",
        "a": "Diabetic emergency: Low blood sugar (hypoglycemia): patient is conscious - give sugar (juice, candy, glucose tablets). Wait 15 min, repeat if needed. High blood sugar (hyperglycemia): give water, seek medical help. If unconscious: call 108, recovery position, do NOT give anything by mouth.",
        "tags": ["diabetes", "blood sugar", "hypoglycemia", "hyperglycemia", "insulin", "diabetic", "glucose"]
    },
    {
        "q": "seizure epilepsy",
        "a": "Seizure response: 1) Protect head with soft padding, 2) Clear area of hazards, 3) Do NOT restrain, 4) Do NOT put anything in mouth, 5) Time the seizure, 6) Turn to recovery position after convulsions stop, 7) Call 108 if: first seizure, lasts >5 min, no recovery, injured, pregnant, in water.",
        "tags": ["seizure", "epilepsy", "convulsion", "fits", "shaking", "epileptic"]
    },
    {
        "q": "drowning near drowning",
        "a": "Drowning: 1) Ensure YOUR safety first, 2) Throw rope/ring buoy - reach with object, 3) Once out: check breathing, 4) Start CPR if not breathing (begin with 5 rescue breaths), 5) Call 108, 6) Keep warm, treat for hypothermia, 7) ALL near-drowning victims need hospital evaluation even if they seem fine.",
        "tags": ["drowning", "water", "swimming", "near drowning", "pool"]
    },
    {
        "q": "head injury concussion",
        "a": "Head injury: 1) Call 108 for unconsciousness, repeated vomiting, seizures, unequal pupils, or severe headache, 2) Do NOT move if spinal injury suspected, 3) Stop bleeding with pressure (not over skull fracture), 4) Keep conscious patient awake initially, 5) Concussion signs: headache, confusion, dizziness, memory problems. Always seek evaluation.",
        "tags": ["head injury", "concussion", "brain injury", "skull", "head trauma"]
    },
    {
        "q": "eye injury",
        "a": "Eye injury: Chemical: flush immediately with water 15-20 min. Foreign object: do NOT rub - flush with water. Penetrating: cover loosely, do NOT remove object, call 108. Black eye: ice pack, seek care if vision changes. Never rub injured eye. Cover both eyes if one is injured.",
        "tags": ["eye", "eye injury", "chemical eye", "foreign body eye", "vision"]
    },
    {
        "q": "heat stroke heat exhaustion",
        "a": "Heat stroke (medical emergency): temp >40°C, no sweating, confusion - call 108, cool immediately. Heat exhaustion: heavy sweating, weakness, cool skin - move to shade, cool water, fluids. Heat stroke cooling: ice packs on neck/armpits/groin, fan, wet sheets. Do NOT give fluids to unconscious person.",
        "tags": ["heat stroke", "heat exhaustion", "hyperthermia", "overheating", "sun stroke"]
    },
    {
        "q": "hypothermia frostbite cold exposure",
        "a": "Hypothermia: Move to warm place, remove wet clothes, warm core first (blankets, warm drinks if conscious), call 108 for severe cases. Do NOT rub skin. Frostbite: Do NOT rub or walk on frostbitten feet, rewarm in warm water (not hot) 37-40°C, do NOT break blisters.",
        "tags": ["hypothermia", "frostbite", "cold", "freezing", "temperature", "cold exposure"]
    },
    {
        "q": "asthma attack inhaler",
        "a": "Asthma attack: 1) Sit upright, lean forward slightly, 2) Use reliever inhaler (blue) every 30-60 seconds up to 10 puffs, 3) Call 108 if no improvement after 10 puffs or severe difficulty breathing, 4) Stay calm, 5) Repeat inhaler every 15 min while waiting for help. Signs of severe attack: cannot speak in sentences, blue lips.",
        "tags": ["asthma", "inhaler", "breathing", "wheeze", "respiratory", "breathlessness"]
    },
    {
        "q": "spinal injury back neck",
        "a": "Spinal injury: Do NOT move patient unless in immediate danger. Keep head, neck, and back aligned at all times. Call 108. If must move: log roll technique with multiple helpers. Signs: neck/back pain after trauma, numbness, tingling, weakness in limbs, inability to move. Immobilize on a firm flat surface.",
        "tags": ["spinal", "spine", "back injury", "neck injury", "paralysis", "vertebra"]
    },
    {
        "q": "pregnancy childbirth emergency",
        "a": "Emergency childbirth: 1) Call 108, 2) Lay mother on her back with knees bent, 3) Support baby's head as it emerges, do NOT pull, 4) If cord around neck: gently slip over head, 5) Keep baby warm, note birth time, 6) Do NOT cut cord unless must - wait for medical help, 7) Placenta: let deliver naturally. Keep both warm.",
        "tags": ["pregnancy", "childbirth", "delivery", "labor", "birth", "obstetric", "pregnant"]
    },
    {
        "q": "electric shock electrocution",
        "a": "Electric shock: 1) Do NOT touch victim while still in contact with source, 2) Turn off power at source/fuse box, 3) Use non-conductive material (dry wood) to separate if source cannot be turned off, 4) Call 108, 5) Start CPR if needed, 6) Treat for burns, 7) All electric shock victims need hospital evaluation.",
        "tags": ["electric shock", "electrocution", "electricity", "lightning"]
    },
    {
        "q": "emergency numbers India",
        "a": "India Emergency Numbers: 108 (Ambulance/Medical), 112 (Universal Emergency), 100 (Police), 101 (Fire), 1066 (Poison Control), 104 (Health Helpline). Hyderabad: 040-27894000 (Apollo), 040-23607777 (NIMS), 040-23327777 (Osmania Hospital). Save these in your phone!",
        "tags": ["emergency number", "ambulance", "helpline", "108", "112", "India", "phone number", "call"]
    },
    {
        "q": "what is lifeline ai",
        "a": "LifeLine AI is India's next-generation Emergency Intelligence Platform. It provides: AI-powered emergency prediction and triage, smart ambulance dispatch, real-time hospital intelligence, weather-aware routing, survival probability scoring, drone coordination, and automated PDF emergency reports. Built for disaster response and smart healthcare.",
        "tags": ["lifeline", "platform", "about", "system", "features"]
    },
    {
        "q": "how to use emergency form",
        "a": "To trigger emergency response: 1) Click 'Emergency Request Portal', 2) Enter patient name, 3) Select emergency type from dropdown, 4) Allow location access or enter manually, 5) Click 'Launch Emergency Response'. The system will assign priority, find nearest hospital, calculate route, generate AI guidance, and create QR code + PDF report.",
        "tags": ["how to use", "emergency form", "submit", "guide", "tutorial", "SOS"]
    },
    {
        "q": "first aid kit contents",
        "a": "Essential first aid kit: Adhesive bandages (various sizes), sterile gauze pads, medical tape, antiseptic wipes, antibiotic ointment, instant cold packs, disposable gloves, CPR face shield, scissors, tweezers, thermometer, pain relievers, antihistamines, emergency blanket, first aid manual. Keep in cool dry place, check expiry dates annually.",
        "tags": ["first aid kit", "supplies", "medical supplies", "kit", "preparation"]
    },
    {
        "q": "nosebleed epistaxis",
        "a": "Nosebleed: 1) Sit leaning slightly forward (not back), 2) Pinch soft part of nose for 10-15 minutes continuously, 3) Breathe through mouth, 4) Apply cold compress to nose bridge, 5) Do NOT tilt head back (blood goes to throat). Seek help if: bleeding >20 min, after head injury, very heavy, on blood thinners.",
        "tags": ["nosebleed", "epistaxis", "nose bleeding", "blood from nose"]
    },
    {
        "q": "dehydration signs treatment",
        "a": "Dehydration signs: dry mouth, dark urine, dizziness, rapid heartbeat, confusion. Mild-moderate: oral rehydration (ORS - 1L water + 6 tsp sugar + 0.5 tsp salt), avoid caffeine/alcohol. Severe (confusion, no urination, rapid breathing): call 108 for IV fluids. Children: prioritize ORS immediately.",
        "tags": ["dehydration", "ORS", "fluid", "water", "rehydration", "thirst"]
    },
]

# ==========================================
# RAG RETRIEVAL ENGINE
# ==========================================

def similarity(a, b):
    """Calculate text similarity score."""
    a_lower = a.lower()
    b_lower = b.lower()
    # Sequence match
    seq_score = SequenceMatcher(None, a_lower, b_lower).ratio()
    # Word overlap
    a_words = set(re.findall(r'\w+', a_lower))
    b_words = set(re.findall(r'\w+', b_lower))
    if a_words and b_words:
        word_score = len(a_words & b_words) / len(a_words | b_words)
    else:
        word_score = 0
    return max(seq_score, word_score)


def retrieve_context(query, top_k=3):
    """Retrieve most relevant knowledge base entries for query."""
    query_lower = query.lower()
    scores = []
    
    for item in EMERGENCY_KNOWLEDGE:
        score = 0
        # Check tag matches
        for tag in item["tags"]:
            if tag.lower() in query_lower:
                score += 2.0
            elif any(word in query_lower for word in tag.lower().split()):
                score += 0.5
        # Check question similarity
        q_score = similarity(query, item["q"])
        score += q_score * 1.5
        
        scores.append((score, item))
    
    scores.sort(key=lambda x: x[0], reverse=True)
    return [item for score, item in scores[:top_k] if score > 0]


def fetch_huggingface_medical_context(query):
    """
    Fetch relevant context from HuggingFace medical datasets.
    Uses the HuggingFace datasets server API (no API key required).
    """
    try:
        # Search MedQuAD dataset via HuggingFace datasets API
        encoded_query = urllib.parse.quote(query[:100])
        url = (
            f"https://datasets-server.huggingface.co/search"
            f"?dataset=lavita%2Fmedical-qa-datasets"
            f"&config=default&split=train"
            f"&query={encoded_query}&offset=0&length=3"
        )
        req = urllib.request.Request(url, headers={'User-Agent': 'LifeLineAI/1.0'})
        with urllib.request.urlopen(req, timeout=5) as response:
            data = json.loads(response.read().decode())
            rows = data.get("rows", [])
            contexts = []
            for row in rows[:2]:
                r = row.get("row", {})
                q = r.get("question", "") or r.get("input", "")
                a = r.get("answer", "") or r.get("output", "") or r.get("response", "")
                if q and a and len(a) > 20:
                    contexts.append(f"Q: {q[:200]}\nA: {a[:400]}")
            return contexts
    except Exception:
        return []


def rag_answer(query):
    """
    Main RAG pipeline:
    1. Retrieve from local knowledge base
    2. Augment with HuggingFace dataset results
    3. Generate structured response
    """
    # Step 1: Retrieve local context
    local_results = retrieve_context(query, top_k=2)
    
    # Step 2: Try HuggingFace augmentation
    hf_contexts = fetch_huggingface_medical_context(query)
    
    # Step 3: Build response
    if local_results:
        best = local_results[0]
        response = best["a"]
        
        # Add HuggingFace context if different/useful
        if hf_contexts:
            hf_extra = hf_contexts[0]
            # Extract answer part only
            hf_ans = hf_extra.split("\nA: ")[-1] if "\nA: " in hf_extra else ""
            if hf_ans and len(hf_ans) > 30 and hf_ans[:50].lower() not in response.lower():
                response += f"\n\n📚 Additional context: {hf_ans[:300]}"
        
        # Add emergency number reminder for critical topics
        if any(tag in ["heart", "stroke", "cardiac arrest", "anaphylaxis", "drowning"] 
               for tag in best.get("tags", [])):
            if "108" not in response:
                response += "\n\n🚨 Emergency: Call 108 immediately!"
        
        return response
    
    elif hf_contexts:
        # Only HuggingFace results
        combined = "\n\n".join(hf_contexts[:2])
        return f"Based on medical guidelines:\n\n{combined}\n\n⚠️ For emergencies, always call 108."
    
    else:
        # Fallback intelligent response
        return generate_fallback_response(query)


def generate_fallback_response(query):
    """Generate a helpful fallback response."""
    query_lower = query.lower()
    
    if any(w in query_lower for w in ["emergency", "help", "sos", "urgent", "critical"]):
        return ("For any medical emergency in India, call **108** (Ambulance) or **112** (Universal Emergency) immediately.\n\n"
                "While waiting: Keep the patient calm and still, monitor breathing, do not give food/water to unconscious patients, "
                "and use LifeLine AI's Emergency Form above to get AI triage and hospital routing assistance.")
    
    if any(w in query_lower for w in ["hospital", "nearest", "where"]):
        return ("Use the LifeLine AI Emergency Form to automatically find the nearest and best-suited hospital based on:\n"
                "• Your real-time GPS location\n• Hospital bed availability\n• Distance and routing\n• Hospital rating\n\n"
                "Just submit an emergency request and the AI will rank hospitals for you.")
    
    if any(w in query_lower for w in ["ambulance", "dispatch", "send"]):
        return ("LifeLine AI's Smart Ambulance Dispatch automatically selects the nearest available ambulance.\n\n"
                "To dispatch: Submit an emergency via the form. In India you can also call **108** directly for free ambulance service. "
                "The system tracks ambulance ETA and provides real-time routing.")
    
    if any(w in query_lower for w in ["hello", "hi", "hey", "greet"]):
        return ("Hello! I'm LifeLine AI Assistant 🚨\n\n"
                "I can help you with:\n• Emergency first aid guidance\n• CPR and life-saving techniques\n"
                "• Medical emergency symptoms\n• How to use this platform\n• Emergency contact numbers\n\n"
                "What do you need help with?")
    
    return (f"I'm trained on emergency medical information. For '{query}', I recommend:\n\n"
            "1. If this is an active emergency → Call **108** now\n"
            "2. For first aid guidance → Ask me specifically (e.g., 'how to treat a burn')\n"
            "3. For platform help → Ask 'how to use emergency form'\n\n"
            "Try asking about: heart attack, stroke, CPR, choking, burns, bleeding, seizures, or any emergency type.")


def chat_response(message):
    """Main entry point for RAG chatbot."""
    if not message or not message.strip():
        return "Please ask me something! I'm here to help with emergency guidance."
    return rag_answer(message.strip())
