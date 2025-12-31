"""
Flask Application: Chicken Disease Classification
4-Class classification with image validation
"""

import os
import warnings
warnings.filterwarnings('ignore')

from flask import Flask, render_template, request
import numpy as np

# Import modules
from config.settings import (
    UPLOAD_FOLDER, MODELS_DIR, 
    CLASS_NAMES, STATUS_COLORS, STATUS_ICONS,
    MAP_BERAT, MAP_MAKAN, MAP_AKTIVITAS
)
from src.feces_detector import DiseaseDetector
from src.treatment import get_treatment

# ============================================
# Initialize Flask App
# ============================================
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ============================================
# Load Models
# ============================================
print("=" * 50)
print("🐔 Chicken Disease Classification System")
print("=" * 50)

# CNN Disease Detector
CNN_MODEL_PATH = os.path.join(MODELS_DIR, "disease_cnn_model.h5")
disease_detector = DiseaseDetector(CNN_MODEL_PATH)

print(f"\n📁 Paths:")
print(f"   Upload: {UPLOAD_FOLDER}")
print(f"   Models: {MODELS_DIR}")
print(f"   Server: http://localhost:5000")
print("=" * 50)


# ============================================
# Routes
# ============================================
@app.route("/")
def index():
    """Home page"""
    return render_template("index.html")


@app.route("/prediksi", methods=["POST"])
def prediksi():
    """Process prediction request"""
    
    # === 1. Handle image upload ===
    foto = request.files.get("foto")
    foto_path = None
    analysis_result = None
    
    if foto and foto.filename != "":
        filename = foto.filename.replace(" ", "_")
        foto_path = os.path.join(UPLOAD_FOLDER, filename)
        foto.save(foto_path)
        
        # Analyze with CNN (includes validation)
        analysis_result = disease_detector.analyze(foto_path)
        
        # Check if image is valid feces
        if not analysis_result.get("is_valid", True):
            return render_template(
                "invalid_image.html",
                reason=analysis_result.get("validation_message", "Gambar tidak valid"),
                score=analysis_result.get("validation_score", 0)
            )
    
    # === 2. Get form inputs ===
    berat = MAP_BERAT.get(request.form.get("berat_badan", "normal"), 1)
    makan = MAP_MAKAN.get(request.form.get("nafsu_makan", "baik"), 1)
    aktivitas = MAP_AKTIVITAS.get(request.form.get("aktivitas", "aktif"), 1)
    suhu = float(request.form.get("suhu_tubuh", 40.0))
    
    # === 3. Determine disease ===
    if analysis_result and analysis_result.get("is_valid", True):
        disease_key = analysis_result["disease_key"]
        confidence = analysis_result["confidence"]
        probabilities = analysis_result["probabilities"]
    else:
        # Fallback based on symptoms
        disease_key = "healthy"
        confidence = 70.0
        probabilities = {"Sehat": 100.0}
        
        # Simple rules if no image
        symptom_score = 0
        if berat == 0: symptom_score += 1
        if makan == 0: symptom_score += 1
        if aktivitas == 0: symptom_score += 1
        if suhu >= 42.0: symptom_score += 2
        
        if symptom_score >= 3:
            disease_key = "newcastle"
            confidence = 60.0
        elif symptom_score >= 2:
            disease_key = "salmonella"
            confidence = 60.0
    
    # === 4. Adjust based on symptoms (dual validation) ===
    if analysis_result and disease_key == "healthy":
        symptom_issues = (berat == 0) + (makan == 0) + (aktivitas == 0) + (suhu >= 41.5)
        if symptom_issues >= 2:
            confidence = max(50, confidence - 15)
    
    # === 5. Get treatment ===
    treatment = get_treatment(disease_key)
    
    # === 6. Prepare display data ===
    disease_name = CLASS_NAMES.get(disease_key, "Sehat")
    status_color = STATUS_COLORS.get(disease_key, STATUS_COLORS["healthy"])
    status_icon = STATUS_ICONS.get(disease_key, "✅")
    
    # Chart data
    grafik = {
        "labels": list(probabilities.keys()),
        "data": list(probabilities.values())
    }
    
    # === 7. Render results ===
    return render_template(
        "hasil.html",
        disease_key=disease_key,
        disease_name=disease_name,
        status_color=status_color,
        status_icon=status_icon,
        confidence=round(confidence, 1),
        probabilities=probabilities,
        treatment=treatment,
        grafik=grafik,
        input_data={
            "berat": "Normal" if berat == 1 else "Turun",
            "makan": "Baik" if makan == 1 else "Buruk",
            "aktivitas": "Aktif" if aktivitas == 1 else "Lemas",
            "suhu": suhu
        }
    )


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
