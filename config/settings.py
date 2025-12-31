"""
Configuration Settings for Chicken Disease Classification
4-Class: Coccidiosis, Salmonella, Newcastle Disease, Healthy
"""

import os

# === Paths ===
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_DIR = os.path.join(BASE_DIR, "dataset")
IMAGES_DIR = os.path.join(DATASET_DIR, "images")
TABULAR_DIR = os.path.join(DATASET_DIR, "tabular")
MODELS_DIR = os.path.join(BASE_DIR, "models")
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")

# Ensure directories exist
os.makedirs(MODELS_DIR, exist_ok=True)
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# === Disease Classes ===
# Order matches ImageDataGenerator alphabetical folder order
DISEASE_CLASSES = {
    0: "coccidiosis",
    1: "healthy",
    2: "newcastle",
    3: "salmonella"
}

CLASS_NAMES = {
    "coccidiosis": "Coccidiosis",
    "healthy": "Sehat",
    "newcastle": "Newcastle Disease",
    "salmonella": "Salmonella"
}

# === Status Display ===
STATUS_COLORS = {
    "coccidiosis": "linear-gradient(135deg, #ef4444, #dc2626)",  # Red
    "healthy": "linear-gradient(135deg, #22c55e, #16a34a)",       # Green
    "newcastle": "linear-gradient(135deg, #f97316, #ea580c)",     # Orange
    "salmonella": "linear-gradient(135deg, #eab308, #ca8a04)"     # Yellow
}

STATUS_ICONS = {
    "coccidiosis": "🔴",
    "healthy": "✅",
    "newcastle": "🟠",
    "salmonella": "🟡"
}

STATUS_SEVERITY = {
    "coccidiosis": 3,   # High
    "healthy": 0,       # None
    "newcastle": 4,     # Critical
    "salmonella": 2     # Medium
}

# === Model Paths ===
CNN_MODEL_PATH = os.path.join(MODELS_DIR, "disease_cnn_model.h5")
TABULAR_MODEL_PATH = os.path.join(MODELS_DIR, "tabular_model.pkl")
CLASS_INDICES_PATH = os.path.join(MODELS_DIR, "class_indices.pkl")

# === Image Settings ===
IMG_SIZE = (224, 224)

# === Form Field Mappings ===
MAP_BERAT = {"normal": 1, "turun": 0}
MAP_MAKAN = {"baik": 1, "buruk": 0}
MAP_AKTIVITAS = {"aktif": 1, "lemas": 0}
MAP_FESES = {
    "normal": "healthy",
    "berdarah": "coccidiosis",
    "putih_hijau": "newcastle",
    "encer_kuning": "salmonella"
}
