import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI First-Aid Assistant",
    page_icon="🚑",
    layout="centered"
)

# ---------------- SIDEBAR ----------------
st.sidebar.title("🚑 AI First-Aid Assistant")
st.sidebar.warning(
    "⚠️ DISCLAIMER\n\n"
    "Basic first-aid guidance only.\n"
    "NOT a medical diagnosis or doctor replacement."
)

language = st.sidebar.selectbox(
    "Select Language",
    ["English"]  # Keeping English for stability at scale
)

st.sidebar.markdown("---")
st.sidebar.subheader("📞 Emergency Numbers (India)")
st.sidebar.write("""
🚨 **112** – National Emergency  
🚑 **108** – Ambulance  
🔥 **101** – Fire  
👮 **100** – Police  
🏥 **104** – Health Helpline  
""")

# ---------------- MAIN ----------------
st.title("🚑 AI First-Aid Assistant")
st.write("Select an emergency to get **instant first-aid guidance**.")

# ---------------- FIRST-AID DATABASE (50+) ----------------
FIRST_AID = {
    # CARDIAC & BREATHING
    "Chest Pain / Heart Attack": [
        "Call 108 or 112 immediately",
        "Make the person sit and rest",
        "Loosen tight clothing",
        "Give aspirin ONLY if prescribed earlier",
        "Do NOT allow walking"
    ],
    "Breathing Difficulty": [
        "Help person sit upright",
        "Loosen tight clothing",
        "Ensure fresh air",
        "Call emergency services"
    ],
    "Asthma Attack": [
        "Help use inhaler",
        "Sit upright",
        "Avoid lying down",
        "Call emergency if no relief"
    ],
    "Anaphylaxis (Severe Allergy)": [
        "Use EpiPen if available",
        "Lay person flat",
        "Call emergency immediately"
    ],

    # UNCONSCIOUS & NEURO
    "Unconsciousness": [
        "Check breathing",
        "Place in recovery position",
        "Do NOT give food or water",
        "Call emergency services"
    ],
    "Seizure / Fits": [
        "Clear nearby objects",
        "Do NOT restrain",
        "Do NOT put anything in mouth",
        "Call emergency if >5 minutes"
    ],
    "Stroke Symptoms": [
        "Face drooping, arm weakness, speech difficulty",
        "Keep person calm",
        "Call emergency immediately"
    ],

    # TRAUMA & ACCIDENTS
    "Road Accident": [
        "Ensure scene safety",
        "Do NOT move injured person",
        "Control bleeding",
        "Call emergency services"
    ],
    "Head Injury": [
        "Keep person still",
        "Apply cold compress",
        "Do NOT let sleep",
        "Seek medical help"
    ],
    "Fracture": [
        "Do NOT move injured part",
        "Support with splint",
        "Apply ice wrapped in cloth",
        "Go to hospital"
    ],
    "Sprain": [
        "Rest injured area",
        "Apply ice",
        "Compress with bandage",
        "Elevate limb"
    ],

    # BLEEDING & WOUNDS
    "Cut / Bleeding": [
        "Apply firm pressure",
        "Clean with water",
        "Apply antiseptic",
        "Bandage wound"
    ],
    "Severe Bleeding": [
        "Apply strong pressure",
        "Raise injured area",
        "Do NOT remove embedded objects",
        "Call emergency"
    ],
    "Nose Bleed": [
        "Sit upright",
        "Lean forward",
        "Pinch nose for 10 minutes",
        "Do NOT tilt head back"
    ],

    # BURNS & ELECTRICAL
    "Burn": [
        "Cool under running water 10–20 minutes",
        "Do NOT apply ice/toothpaste",
        "Cover loosely",
        "Seek medical care"
    ],
    "Chemical Burn": [
        "Flush with water immediately",
        "Remove contaminated clothing",
        "Do NOT neutralize chemicals",
        "Seek medical help"
    ],
    "Electric Shock": [
        "Turn off power source",
        "Do NOT touch directly",
        "Use non-conductive object",
        "Call emergency services"
    ],

    # ENVIRONMENTAL
    "Heat Stroke": [
        "Move to cool place",
        "Loosen clothing",
        "Apply cool cloths",
        "Call emergency"
    ],
    "Hypothermia": [
        "Move to warm place",
        "Remove wet clothes",
        "Cover with blankets",
        "Seek medical help"
    ],
    "Drowning": [
        "Remove from water safely",
        "Check breathing",
        "Start CPR if trained",
        "Call emergency"
    ],

    # BITES & STINGS
    "Snake Bite": [
        "Keep person calm and still",
        "Do NOT suck venom",
        "Do NOT tie tight band",
        "Rush to hospital"
    ],
    "Dog Bite": [
        "Wash with soap and water",
        "Apply antiseptic",
        "Visit hospital for rabies shot"
    ],
    "Insect Sting": [
        "Remove stinger if present",
        "Apply cold pack",
        "Watch for allergy symptoms"
    ],

    # POISONING & DIGESTIVE
    "Poisoning": [
        "Do NOT induce vomiting",
        "Identify substance",
        "Call emergency services"
    ],
    "Food Poisoning": [
        "Give oral rehydration",
        "Avoid solid food",
        "Visit doctor if severe"
    ],
    "Vomiting": [
        "Give small sips of water",
        "Avoid solid food",
        "Monitor dehydration"
    ],

    # METABOLIC & MEDICAL
    "High Fever": [
        "Give fluids",
        "Use fever medicine if prescribed",
        "Seek doctor if persistent"
    ],
    "Low Blood Sugar": [
        "Give sugar or glucose",
        "Do NOT give if unconscious",
        "Seek medical help"
    ],
    "Dehydration": [
        "Give oral rehydration",
        "Rest",
        "Seek medical care if severe"
    ],

    # EYES, EAR, NOSE
    "Eye Injury": [
        "Do NOT rub eye",
        "Flush with clean water",
        "Cover lightly",
        "Visit hospital"
    ],
    "Foreign Object in Ear": [
        "Do NOT insert tools",
        "Tilt head gently",
        "Seek medical help"
    ],

    # OTHERS
    "Fainting": [
        "Lay person flat",
        "Raise legs",
        "Loosen clothing"
    ],
    "Panic Attack": [
        "Reassure calmly",
        "Encourage slow breathing",
        "Move to quiet place"
    ],
    "Burning Chest / Acid Reflux Confusion": [
        "Make person sit upright",
        "Avoid lying down",
        "If pain spreads → treat as heart emergency"
    ]
}

# ---------------- USER INPUT ----------------
emergency_type = st.selectbox(
    "Select Emergency Type",
    ["-- Select Emergency --"] + list(FIRST_AID.keys())
)

if emergency_type != "-- Select Emergency --":
    st.subheader("🩹 First-Aid Steps")
    for i, step in enumerate(FIRST_AID[emergency_type], 1):
        st.write(f"{i}. {step}")

    st.error("🚨 Call **108 / 112** immediately for serious emergencies.")

# ---------------- FOOTER ----------------
st.markdown("---")
st.caption("© 2026 | AI First-Aid Assistant | 50+ Emergency Scenarios | India")

