"""
CNN Training Script for 4-Class Disease Classification
OPTIMIZED VERSION with Fine-Tuning
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np

try:
    import tensorflow as tf
    
    gpus = tf.config.list_physical_devices('GPU')
    if gpus:
        print(f"✅ GPU Detected: {len(gpus)} device(s)")
        for gpu in gpus:
            try:
                tf.config.experimental.set_memory_growth(gpu, True)
            except:
                pass
    else:
        print("⚠️ No GPU detected, using CPU")
        
except ImportError:
    print("❌ TensorFlow not installed!")
    sys.exit(1)

from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout, BatchNormalization
from tensorflow.keras.models import Model
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint, ReduceLROnPlateau
from sklearn.utils.class_weight import compute_class_weight
import pickle

# ============================================
# CONFIGURATION
# ============================================
IMG_SIZE = (224, 224)
BATCH_SIZE = 32

# Phase 1: Train head only
EPOCHS_PHASE1 = 15

# Phase 2: Fine-tune last layers
EPOCHS_PHASE2 = 20
FINE_TUNE_LAYERS = 50  # Unfreeze last 50 layers

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_DIR = os.path.join(BASE_DIR, "dataset", "images")
MODELS_DIR = os.path.join(BASE_DIR, "models")
MODEL_PATH = os.path.join(MODELS_DIR, "disease_cnn_model.h5")

os.makedirs(MODELS_DIR, exist_ok=True)

print("=" * 60)
print("🐔 CNN TRAINING: OPTIMIZED 4-Class Classification")
print("=" * 60)

# Check dataset
classes = ['coccidiosis', 'healthy', 'newcastle', 'salmonella']
print(f"\n📊 Dataset Info:")
total = 0
class_counts = {}
for cls in classes:
    cls_path = os.path.join(DATASET_DIR, cls)
    if os.path.exists(cls_path):
        count = len(os.listdir(cls_path))
        print(f"   {cls}: {count}")
        class_counts[cls] = count
        total += count
print(f"   Total: {total}")

# ============================================
# DATA AUGMENTATION (Stronger for better generalization)
# ============================================
train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=30,
    width_shift_range=0.25,
    height_shift_range=0.25,
    shear_range=0.2,
    zoom_range=0.25,
    horizontal_flip=True,
    vertical_flip=True,  # Added
    brightness_range=[0.8, 1.2],  # Added
    fill_mode='nearest',
    validation_split=0.2
)

val_datagen = ImageDataGenerator(
    rescale=1./255,
    validation_split=0.2
)

print(f"\n🔄 Loading images...")

train_generator = train_datagen.flow_from_directory(
    DATASET_DIR,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    subset='training',
    shuffle=True
)

val_generator = val_datagen.flow_from_directory(
    DATASET_DIR,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    subset='validation',
    shuffle=False
)

print(f"   Training: {train_generator.samples}")
print(f"   Validation: {val_generator.samples}")
print(f"   Classes: {train_generator.class_indices}")

NUM_CLASSES = len(train_generator.class_indices)

# ============================================
# CLASS WEIGHTS (Extra boost for Newcastle minority)
# ============================================
class_weights = compute_class_weight(
    'balanced',
    classes=np.unique(train_generator.classes),
    y=train_generator.classes
)

# Extra boost for Newcastle (index 2) since it's the minority
newcastle_idx = train_generator.class_indices.get('newcastle', 2)
class_weights[newcastle_idx] *= 1.5

class_weight_dict = {i: w for i, w in enumerate(class_weights)}
print(f"\n⚖️ Class Weights (boosted Newcastle): {class_weight_dict}")

# ============================================
# BUILD MODEL
# ============================================
print(f"\n🏗️ Building MobileNetV2 model...")

base_model = MobileNetV2(
    weights='imagenet',
    include_top=False,
    input_shape=(IMG_SIZE[0], IMG_SIZE[1], 3)
)

# Initially freeze all
base_model.trainable = False

# Classification head (deeper for better features)
x = base_model.output
x = GlobalAveragePooling2D()(x)
x = BatchNormalization()(x)
x = Dense(512, activation='relu')(x)
x = Dropout(0.4)(x)
x = Dense(256, activation='relu')(x)
x = Dropout(0.3)(x)
x = Dense(128, activation='relu')(x)
x = Dropout(0.2)(x)
predictions = Dense(NUM_CLASSES, activation='softmax')(x)

model = Model(inputs=base_model.input, outputs=predictions)

# ============================================
# PHASE 1: TRAIN HEAD ONLY
# ============================================
print(f"\n" + "=" * 60)
print(f"📍 PHASE 1: Training Classification Head ({EPOCHS_PHASE1} epochs)")
print("=" * 60)

model.compile(
    optimizer=Adam(learning_rate=0.001),
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

callbacks_p1 = [
    EarlyStopping(
        monitor='val_accuracy',
        patience=5,
        restore_best_weights=True,
        verbose=1
    ),
    ReduceLROnPlateau(
        monitor='val_loss',
        factor=0.5,
        patience=2,
        min_lr=1e-5,
        verbose=1
    )
]

steps_per_epoch = train_generator.samples // BATCH_SIZE
validation_steps = val_generator.samples // BATCH_SIZE

history1 = model.fit(
    train_generator,
    steps_per_epoch=steps_per_epoch,
    epochs=EPOCHS_PHASE1,
    validation_data=val_generator,
    validation_steps=validation_steps,
    callbacks=callbacks_p1,
    class_weight=class_weight_dict,
    verbose=1
)

# Evaluate phase 1
val_generator.reset()
val_loss1, val_acc1 = model.evaluate(val_generator, verbose=0)
print(f"\n📊 Phase 1 Results: Accuracy = {val_acc1*100:.2f}%")

# ============================================
# PHASE 2: FINE-TUNING
# ============================================
print(f"\n" + "=" * 60)
print(f"📍 PHASE 2: Fine-Tuning Last {FINE_TUNE_LAYERS} Layers ({EPOCHS_PHASE2} epochs)")
print("=" * 60)

# Unfreeze top layers
base_model.trainable = True
for layer in base_model.layers[:-FINE_TUNE_LAYERS]:
    layer.trainable = False

trainable_count = sum([1 for l in base_model.layers if l.trainable])
print(f"   Unfrozen layers: {trainable_count}")

# Recompile with lower learning rate
model.compile(
    optimizer=Adam(learning_rate=0.0001),  # 10x lower
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

callbacks_p2 = [
    EarlyStopping(
        monitor='val_accuracy',
        patience=8,
        restore_best_weights=True,
        verbose=1
    ),
    ReduceLROnPlateau(
        monitor='val_loss',
        factor=0.5,
        patience=3,
        min_lr=1e-7,
        verbose=1
    ),
    ModelCheckpoint(
        MODEL_PATH,
        monitor='val_accuracy',
        save_best_only=True,
        verbose=1
    )
]

train_generator.reset()
val_generator.reset()

history2 = model.fit(
    train_generator,
    steps_per_epoch=steps_per_epoch,
    epochs=EPOCHS_PHASE2,
    validation_data=val_generator,
    validation_steps=validation_steps,
    callbacks=callbacks_p2,
    class_weight=class_weight_dict,
    verbose=1
)

# ============================================
# FINAL EVALUATION
# ============================================
print("\n" + "=" * 60)
print("📈 FINAL EVALUATION")
print("=" * 60)

val_generator.reset()
val_loss, val_acc = model.evaluate(val_generator, verbose=0)
print(f"   Validation Loss: {val_loss:.4f}")
print(f"   Validation Accuracy: {val_acc*100:.2f}%")

# Improvement
improvement = (val_acc - val_acc1) * 100
print(f"   Improvement from Phase 1: +{improvement:.2f}%")

# Save
model.save(MODEL_PATH)

# Merge histories
full_history = {}
for key in history1.history:
    full_history[key] = history1.history[key] + history2.history[key]

history_path = os.path.join(MODELS_DIR, "training_history.pkl")
with open(history_path, 'wb') as f:
    pickle.dump(full_history, f)

class_indices_path = os.path.join(MODELS_DIR, "class_indices.pkl")
with open(class_indices_path, 'wb') as f:
    pickle.dump(train_generator.class_indices, f)

print("\n" + "=" * 60)
print("✅ OPTIMIZED TRAINING COMPLETE!")
print(f"   Model: {MODEL_PATH}")
print(f"   Final Accuracy: {val_acc*100:.2f}%")
print(f"   Classes: {train_generator.class_indices}")
print("=" * 60)
