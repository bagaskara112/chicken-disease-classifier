"""
Disease Detector Module with STRICT Image Validation
Only accepts chicken feces images, rejects everything else
"""

import os
import numpy as np

# Check TensorFlow and OpenCV availability
TF_AVAILABLE = False
CV2_AVAILABLE = False

try:
    import tensorflow as tf
    from tensorflow.keras.models import load_model
    from tensorflow.keras.preprocessing import image
    TF_AVAILABLE = True
except ImportError:
    print("⚠️ TensorFlow not available")

try:
    import cv2
    CV2_AVAILABLE = True
except ImportError:
    print("⚠️ OpenCV not available")


class DiseaseDetector:
    """
    CNN-based disease detector with STRICT validation
    Only accepts images that look like chicken feces
    """
    
    # STRICT: High confidence required
    MIN_CONFIDENCE_THRESHOLD = 65.0
    
    # STRICT: Minimum feces-like color coverage
    MIN_FECES_COLOR_RATIO = 0.25
    
    # Feces-like colors
    FECES_COLORS = {
        'brown': {'lower': np.array([5, 30, 20]), 'upper': np.array([25, 255, 180])},
        'dark_brown': {'lower': np.array([0, 20, 5]), 'upper': np.array([20, 180, 80])},
        'olive_green': {'lower': np.array([25, 30, 20]), 'upper': np.array([50, 200, 150])},
        'dark_green': {'lower': np.array([35, 40, 20]), 'upper': np.array([85, 255, 120])},
        'white_urate': {'lower': np.array([0, 0, 160]), 'upper': np.array([180, 50, 255])},
        'yellow_sick': {'lower': np.array([18, 80, 80]), 'upper': np.array([35, 255, 255])},
        'red_blood': {'lower': np.array([0, 100, 50]), 'upper': np.array([10, 255, 200])},
        'cream': {'lower': np.array([15, 20, 120]), 'upper': np.array([30, 100, 220])}
    }
    
    # Non-feces colors (anime, sky, etc)
    NONFECES_COLORS = {
        'sky_blue': {'lower': np.array([90, 50, 100]), 'upper': np.array([130, 255, 255])},
        'bright_blue': {'lower': np.array([100, 150, 150]), 'upper': np.array([130, 255, 255])},
        'bright_pink': {'lower': np.array([140, 100, 150]), 'upper': np.array([170, 255, 255])},
        'purple': {'lower': np.array([130, 100, 100]), 'upper': np.array([160, 255, 255])},
        'cyan': {'lower': np.array([80, 100, 150]), 'upper': np.array([100, 255, 255])},
        'grass_green': {'lower': np.array([35, 100, 100]), 'upper': np.array([80, 255, 255])},
    }
    
    # CHICKEN-SPECIFIC colors to detect and reject
    CHICKEN_COLORS = {
        'red_comb': {'lower': np.array([0, 150, 100]), 'upper': np.array([10, 255, 255])},  # Red comb/wattle
        'red_comb2': {'lower': np.array([170, 150, 100]), 'upper': np.array([180, 255, 255])},  # Red wrap-around
        'orange_beak': {'lower': np.array([10, 150, 150]), 'upper': np.array([25, 255, 255])},  # Orange beak
        'yellow_beak': {'lower': np.array([20, 150, 150]), 'upper': np.array([35, 255, 255])},  # Yellow beak
        'black_eye': {'lower': np.array([0, 0, 0]), 'upper': np.array([180, 255, 30])},  # Black eye area
    }
    
    def __init__(self, model_path=None):
        self.model = None
        self.img_size = (224, 224)
        self.class_names = {
            0: "coccidiosis",
            1: "healthy",
            2: "newcastle",
            3: "salmonella"
        }
        self.class_labels = {
            "coccidiosis": "Coccidiosis",
            "healthy": "Sehat",
            "newcastle": "Newcastle Disease",
            "salmonella": "Salmonella"
        }
        
        if model_path and os.path.exists(model_path) and TF_AVAILABLE:
            try:
                self.model = load_model(model_path)
                print(f"✅ Disease CNN model loaded: {model_path}")
            except Exception as e:
                print(f"❌ Error loading model: {e}")
    
    def validate_feces_image(self, image_path):
        """
        STRICT validation - only accept feces-like images
        """
        if not CV2_AVAILABLE:
            return True, "Validasi dilewati", 100
        
        try:
            img = cv2.imread(image_path)
            if img is None:
                return False, "Gambar tidak dapat dibaca", 0
            
            # Resize for analysis
            img_resized = cv2.resize(img, (300, 300))
            hsv = cv2.cvtColor(img_resized, cv2.COLOR_BGR2HSV)
            gray = cv2.cvtColor(img_resized, cv2.COLOR_BGR2GRAY)
            total_pixels = img_resized.shape[0] * img_resized.shape[1]
            
            issues = []
            score = 0
            
            # ============================================
            # CHECK 1: Feces Color Coverage (must have feces colors)
            # ============================================
            feces_mask = np.zeros((300, 300), dtype=np.uint8)
            for color_name, ranges in self.FECES_COLORS.items():
                mask = cv2.inRange(hsv, ranges['lower'], ranges['upper'])
                feces_mask = cv2.bitwise_or(feces_mask, mask)
            
            feces_ratio = np.count_nonzero(feces_mask) / total_pixels
            
            if feces_ratio >= 0.35:
                score += 35
            elif feces_ratio >= 0.25:
                score += 25
            elif feces_ratio >= 0.15:
                score += 15
            else:
                issues.append(f"warna tidak seperti feses (hanya {feces_ratio*100:.0f}%)")
            
            # ============================================
            # CHECK 2: Non-Feces Color Detection (must NOT have anime/cartoon colors)
            # ============================================
            nonfeces_mask = np.zeros((300, 300), dtype=np.uint8)
            for color_name, ranges in self.NONFECES_COLORS.items():
                mask = cv2.inRange(hsv, ranges['lower'], ranges['upper'])
                nonfeces_mask = cv2.bitwise_or(nonfeces_mask, mask)
            
            nonfeces_ratio = np.count_nonzero(nonfeces_mask) / total_pixels
            
            if nonfeces_ratio < 0.10:
                score += 25
            elif nonfeces_ratio < 0.20:
                score += 15
            elif nonfeces_ratio < 0.30:
                score += 5
            else:
                issues.append(f"terlalu banyak warna non-feses ({nonfeces_ratio*100:.0f}%)")
            
            # ============================================
            # CHECK 2.5: CHICKEN DETECTION (reject chicken photos)
            # ============================================
            chicken_mask = np.zeros((300, 300), dtype=np.uint8)
            for color_name, ranges in self.CHICKEN_COLORS.items():
                mask = cv2.inRange(hsv, ranges['lower'], ranges['upper'])
                chicken_mask = cv2.bitwise_or(chicken_mask, mask)
            
            chicken_ratio = np.count_nonzero(chicken_mask) / total_pixels
            
            # Find contours to detect structured shapes (chicken body)
            contours, _ = cv2.findContours(cv2.Canny(gray, 50, 150), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            large_contours = [c for c in contours if cv2.contourArea(c) > 1000]
            
            # Chickens have: red comb (>1%), black eye areas, and structured large contours
            has_red_comb = False
            red_comb_mask = cv2.inRange(hsv, np.array([0, 150, 100]), np.array([10, 255, 255]))
            red_comb_mask2 = cv2.inRange(hsv, np.array([170, 150, 100]), np.array([180, 255, 255]))
            red_ratio = (np.count_nonzero(red_comb_mask) + np.count_nonzero(red_comb_mask2)) / total_pixels
            if red_ratio > 0.01:  # More than 1% bright red = likely chicken comb
                has_red_comb = True
            
            # Check for circular/oval shapes (eyes, face)
            circular_shapes = 0
            for contour in large_contours:
                if len(contour) >= 5:
                    ellipse = cv2.fitEllipse(contour)
                    (_, _), (ma, MA), _ = ellipse
                    if MA > 0 and 0.5 < ma/MA < 1.5:  # Roughly circular
                        circular_shapes += 1
            
            # If has red comb OR many structured shapes with chicken colors = reject
            if has_red_comb and chicken_ratio > 0.05:
                score -= 30
                issues.append("terdeteksi jengger merah (seperti gambar ayam)")
            
            if circular_shapes >= 2 and len(large_contours) >= 3:
                # Many structured shapes = likely animal photo, not feces blob
                score -= 15
                issues.append("terdeteksi bentuk terstruktur (bukan feses)")
            
            # ============================================
            # CHECK 3: Texture Analysis (feces has organic texture)
            # ============================================
            laplacian = cv2.Laplacian(gray, cv2.CV_64F)
            texture_var = laplacian.var()
            
            # Real feces photos: texture variance typically 200-3000
            # Cartoon/anime: very low (<100) or very uniform
            if 150 < texture_var < 5000:
                score += 20
            elif 50 < texture_var < 8000:
                score += 10
            else:
                if texture_var < 50:
                    issues.append("tekstur terlalu halus (seperti gambar kartun/anime)")
                else:
                    issues.append("tekstur tidak natural")
            
            # ============================================
            # CHECK 4: Color Uniformity (cartoons have large uniform areas)
            # ============================================
            # Check saturation standard deviation
            saturation = hsv[:, :, 1]
            sat_std = np.std(saturation)
            
            # Check value (brightness) standard deviation
            value = hsv[:, :, 2]
            val_std = np.std(value)
            
            if sat_std > 40 and val_std > 40:
                score += 15
            elif sat_std > 25 and val_std > 25:
                score += 8
            else:
                issues.append("warna terlalu seragam (bukan foto asli)")
            
            # ============================================
            # CHECK 5: Edge Detection (feces has organic edges, not sharp cartoon lines)
            # ============================================
            edges = cv2.Canny(gray, 50, 150)
            edge_ratio = np.count_nonzero(edges) / total_pixels
            
            # Feces: moderate edges (0.03-0.15)
            # Cartoons: many sharp edges (>0.20) or very few
            if 0.02 < edge_ratio < 0.18:
                score += 5
            elif edge_ratio > 0.25:
                issues.append("terlalu banyak garis tegas (seperti gambar ilustrasi)")
            
            # ============================================
            # FINAL DECISION
            # ============================================
            # Require score >= 50 to pass
            if score >= 50:
                return True, "Gambar valid sebagai feses", score
            else:
                if not issues:
                    issues.append("tidak terdeteksi sebagai foto feses ayam")
                reason = "Gambar bukan feses ayam: " + "; ".join(issues)
                return False, reason, score
                
        except Exception as e:
            print(f"⚠️ Validation error: {e}")
            # On error, be strict - reject
            return False, f"Error validasi: {str(e)}", 0
    
    def predict(self, image_path):
        if self.model is None:
            return "healthy", 50.0, {}
        
        try:
            img = image.load_img(image_path, target_size=self.img_size)
            img_array = image.img_to_array(img)
            img_array = np.expand_dims(img_array, axis=0)
            img_array = img_array / 255.0
            
            predictions = self.model.predict(img_array, verbose=0)[0]
            
            class_idx = int(np.argmax(predictions))
            confidence = float(predictions[class_idx] * 100)
            disease_key = self.class_names.get(class_idx, "healthy")
            
            all_probs = {
                self.class_names[i]: float(predictions[i] * 100)
                for i in range(len(predictions))
            }
            
            return disease_key, confidence, all_probs
            
        except Exception as e:
            print(f"❌ Prediction error: {e}")
            return "healthy", 50.0, {}
    
    def analyze(self, image_path, skip_validation=False):
        """
        Full analysis with STRICT validation
        """
        result = {
            "is_valid": False,
            "validation_message": "",
            "validation_score": 0,
            "disease_key": "healthy",
            "disease_name": "Sehat",
            "confidence": 0.0,
            "probabilities": {},
            "is_sick": False,
            "severity": 0
        }
        
        # Step 1: STRICT Color/Texture Validation
        if not skip_validation:
            is_valid, reason, score = self.validate_feces_image(image_path)
            result["validation_score"] = score
            
            if not is_valid:
                result["is_valid"] = False
                result["validation_message"] = reason
                return result
        
        # Step 2: CNN Prediction
        disease_key, confidence, all_probs = self.predict(image_path)
        
        # Step 3: STRICT Confidence Check
        # If CNN is not confident, it's probably not a feces image
        if confidence < self.MIN_CONFIDENCE_THRESHOLD:
            result["is_valid"] = False
            result["validation_message"] = f"Model tidak yakin ini feses ayam (confidence: {confidence:.0f}%, minimum: {self.MIN_CONFIDENCE_THRESHOLD:.0f}%)"
            result["validation_score"] = int(confidence)
            return result
        
        # Step 4: Additional check - if probabilities are too spread out, reject
        probs_array = list(all_probs.values())
        prob_std = np.std(probs_array)
        if prob_std < 10:  # All classes have similar probability = model confused
            result["is_valid"] = False
            result["validation_message"] = "Model tidak dapat mengenali gambar ini sebagai feses ayam"
            result["validation_score"] = int(confidence)
            return result
        
        # PASSED ALL CHECKS
        result.update({
            "is_valid": True,
            "validation_message": "Gambar valid",
            "disease_key": disease_key,
            "disease_name": self.class_labels.get(disease_key, "Unknown"),
            "confidence": round(confidence, 1),
            "probabilities": {
                self.class_labels.get(k, k): round(v, 1)
                for k, v in all_probs.items()
            },
            "is_sick": disease_key != "healthy",
            "severity": self._get_severity(disease_key)
        })
        
        return result
    
    def _get_severity(self, disease_key):
        severity_map = {
            "healthy": 0,
            "salmonella": 2,
            "coccidiosis": 3,
            "newcastle": 4
        }
        return severity_map.get(disease_key, 1)
