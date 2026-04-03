from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# ✅ Allow frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Temporary storage
patients = []

@app.get("/")
def home():
    return {"message": "API running successfully"}

# 🧠 SMART AI-LIKE DIAGNOSIS
@app.get("/diagnose")
def diagnose(symptom: str, username: str):

    s = symptom.lower()

    # 🔥 MULTI-SYMPTOM CONDITIONS
    if ("fever" in s and "cough" in s):
        return {
            "disease": "Flu",
            "treatment": "Paracetamol, rest, warm fluids"
        }

    elif ("stomach" in s and "pain" in s):
        return {
            "disease": "Food Poisoning",
            "treatment": "ORS, hydration, light food"
        }

    elif ("headache" in s and "fever" in s):
        return {
            "disease": "Viral Infection",
            "treatment": "Paracetamol, rest"
        }

    elif ("cough" in s and "breath" in s):
        return {
            "disease": "Asthma",
            "treatment": "Inhaler, avoid dust, medication"
        }

    # ❤️ HEART CONDITIONS
    elif ("chest" in s and "pain" in s):
        return {
            "disease": "Heart Attack (Risk)",
            "treatment": "Immediate emergency care, ECG required"
        }

    elif ("heart" in s or "palpitations" in s):
        return {
            "disease": "Heart Palpitations",
            "treatment": "Reduce stress, consult cardiologist"
        }

    # 🫁 LUNG CONDITIONS
    elif ("breath" in s or "breathing" in s or "shortness" in s):
        return {
            "disease": "Respiratory Problem",
            "treatment": "Inhaler, oxygen support if severe"
        }

    # 🦴 BONE CONDITIONS
    elif ("fracture" in s or "broken" in s):
        return {
            "disease": "Bone Fracture",
            "treatment": "X-ray, cast, medical treatment"
        }

    elif ("bone" in s or "joint" in s or "knee" in s):
        return {
            "disease": "Arthritis",
            "treatment": "Pain relief, physiotherapy"
        }

    elif ("back pain" in s):
        return {
            "disease": "Muscle Strain",
            "treatment": "Rest, pain relief, stretching"
        }

    # 🔹 SINGLE SYMPTOMS
    elif "faint" in s or "fainting" in s:
        return {
            "disease": "Low Blood Pressure",
            "treatment": "Glucose, fluids, rest"
        }

    elif "fever" in s:
        return {"disease": "Viral Fever", "treatment": "Paracetamol, rest"}

    elif "cough" in s:
        return {"disease": "Common Cold", "treatment": "Cough syrup"}

    elif "stomach" in s:
        return {"disease": "Gastritis", "treatment": "Antacids"}

    elif "vomit" in s:
        return {"disease": "Food Poisoning", "treatment": "ORS"}

    elif "headache" in s:
        return {"disease": "Migraine", "treatment": "Pain relief tablets"}

    else:
        return {
            "disease": "General Checkup Needed",
            "treatment": "Consult doctor"
        }

# 💾 SAVE PATIENT
@app.post("/save_patient")
def save_patient(data: dict):
    patients.append(data)
    return {"message": "Patient saved successfully"}

# 📊 GET HISTORY
@app.get("/patients")
def get_patients():
    return patients