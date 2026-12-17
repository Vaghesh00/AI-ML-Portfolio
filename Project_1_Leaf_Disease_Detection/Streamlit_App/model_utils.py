# """
# model_utils.py  (FIXED)
# -----------------------
# Root causes fixed:

#   BUG 1 — Always predicts same class with 100% confidence:
#     Your training code bakes preprocess_input INSIDE the model:
#         inputs = layers.Input(...)
#         x = mobilenet_v3.preprocess_input(inputs)   ← inside model graph!
#         x = base_model(x)
#     The old code passed img/255.0 [0,1] to model.predict(), then
#     the model's internal preprocess_input applied x/127.5 - 1 again,
#     collapsing ALL pixels to ≈ -1.0 → softmax saturated → same class 100%.
#     FIX: pass raw float32 [0, 255] to every model call.

#   BUG 2 — GradCAM highlights wrong region:
#     Old grad_model started from base_model.input (which is AFTER
#     preprocess_input), but was being fed the raw [0,1] image.
#     Gradients flowed through wrong activations.
#     FIX: build grad_model from model.input so preprocess_input fires
#     exactly once, matching training.

# Rule:
#     img_display  → float32 [0, 1]   — visualization ONLY (drawing, overlay)
#     input_img    → float32 [0, 255] — every model.predict / grad call
# """

# import json
# import numpy as np
# import cv2
# import tensorflow as tf
# from sklearn.cluster import KMeans

# # ── Constants ─────────────────────────────────────────────────────────────────
# IMG_SIZE    = 192
# ACE_PATCHES = 32
# ACE_K       = 5
# CONV_LAYER  = "conv_1"   # last conv layer inside MobileNetV3Large


# # ── 1. Load model + build sub-models ──────────────────────────────────────────
# def load_model_and_classes(model_path: str, classes_path: str):
#     """
#     Returns:
#         model          – full Keras model  (input: float32 [0,255])
#         class_names    – list[str]
#         gradcam_model  – model.input → [conv_1_out, predictions]
#         feature_model  – model.input → base_model features
#     """
#     model = tf.keras.models.load_model(model_path)
#     with open(classes_path, "r") as f:
#         class_names = json.load(f)

#     base_model = model.get_layer("MobileNetV3Large")

#     # Sub-model inside base: base.input → [conv_1, base.output]
#     inner = tf.keras.Model(
#         inputs  = base_model.input,
#         outputs = [base_model.get_layer(CONV_LAYER).output, base_model.output],
#     )

#     # GradCAM model rooted at model.input (includes preprocess_input)
#     inp    = model.input
#     x_prep = tf.keras.applications.mobilenet_v3.preprocess_input(inp)
#     conv_out, base_out = inner(x_prep)

#     head = base_out
    
#     # --- Keras 3 Output Fix ---
#     if isinstance(head, (list, tuple)):
#         head = head[0]

#     for layer in model.layers[2:]:   # skip Input (0) and MobileNetV3Large (1)
#         head = layer(head)
#         if isinstance(head, (list, tuple)):
#             head = head[0]
#     # --------------------------

#     gradcam_model = tf.keras.Model(inputs=inp, outputs=[conv_out, head])

#     # Feature model rooted at model.input (includes preprocess_input)
#     x_prep2   = tf.keras.applications.mobilenet_v3.preprocess_input(inp)
#     feat_out  = base_model(x_prep2)
#     feature_model = tf.keras.Model(inputs=inp, outputs=feat_out)

#     return model, class_names, gradcam_model, feature_model


# # ── 2. Preprocessing ──────────────────────────────────────────────────────────
# def preprocess(image_input):
#     """
#     Returns:
#         img_display  float32 [0,1]   (IMG_SIZE,IMG_SIZE,3)  ← for drawing only
#         input_img    float32 [0,255] (1,IMG_SIZE,IMG_SIZE,3) ← for all models
#     """
#     if isinstance(image_input, str):
#         raw = cv2.imread(image_input)
#         if raw is None:
#             raise FileNotFoundError(image_input)
#         raw = cv2.cvtColor(raw, cv2.COLOR_BGR2RGB)
#     else:
#         raw = image_input.copy()
#         if raw.dtype != np.uint8:
#             raw = (raw * 255).clip(0, 255).astype(np.uint8)

#     raw         = cv2.resize(raw, (IMG_SIZE, IMG_SIZE)).astype(np.uint8)
#     img_display = raw.astype("float32") / 255.0
#     input_img   = np.expand_dims(raw.astype("float32"), axis=0)   # [0,255]
#     return img_display, input_img


# # ── 3. Predict ────────────────────────────────────────────────────────────────
# def predict(model, input_img, class_names):
#     """input_img: float32 [0,255]"""
#     preds      = model.predict(input_img, verbose=0)[0]
#     class_idx  = int(np.argmax(preds))
#     class_name = class_names[class_idx]
#     confidence = float(preds[class_idx]) * 100
#     top5_idx   = np.argsort(preds)[::-1][:5]
#     top5       = [(class_names[i], round(float(preds[i]) * 100, 2)) for i in top5_idx]
#     return class_idx, class_name, confidence, top5, preds


# # ── 4. GradCAM ────────────────────────────────────────────────────────────────
# def gradcam(gradcam_model, input_img, class_idx):
#     """
#     gradcam_model: from load_model_and_classes — starts at model.input
#     input_img: float32 [0,255]

#     Returns:
#         heatmap_resized  float32 (IMG_SIZE,IMG_SIZE) [0,1]
#         mask             bool   (IMG_SIZE,IMG_SIZE)
#         disease_area     float  fraction [0,1]
#     """
#     inp_t = tf.cast(input_img, tf.float32)

#     with tf.GradientTape() as tape:
#         tape.watch(inp_t)
#         conv_outputs, preds = gradcam_model(inp_t, training=False)
#         tape.watch(conv_outputs)
#         loss = preds[:, class_idx]

#     grads        = tape.gradient(loss, conv_outputs)
#     pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2)).numpy()
#     conv_out     = conv_outputs[0].numpy()

#     # Weight each feature map by its pooled gradient
#     for i in range(pooled_grads.shape[-1]):
#         conv_out[:, :, i] *= pooled_grads[i]

#     heatmap = np.mean(conv_out, axis=-1)
#     heatmap = np.maximum(heatmap, 0)
#     heatmap /= (np.max(heatmap) + 1e-8)

#     heatmap_resized = cv2.resize(heatmap, (IMG_SIZE, IMG_SIZE))
#     threshold       = np.percentile(heatmap_resized, 60)   # top 40% activation
#     mask            = heatmap_resized > threshold
#     disease_area    = float(np.sum(mask)) / mask.size

#     return heatmap_resized, mask, disease_area


# # ── 5. ACE ────────────────────────────────────────────────────────────────────
# def run_ace(img_display, feature_model, model, preds, class_idx):
#     """
#     img_display:  float32 [0,1] — used for patch extraction + visualization
#     feature_model / model: both expect float32 [0,255] inputs
#     """
#     patches, coords = _extract_patches(img_display, ACE_PATCHES)
#     if len(patches) == 0:
#         return {}, np.array([]), {}, np.array([]), np.array([]), []

#     # Feature extraction — convert patches [0,1] → [0,255]
#     resized     = np.array([cv2.resize(p, (IMG_SIZE, IMG_SIZE)) for p in patches],
#                            dtype="float32")
#     features    = feature_model.predict(resized * 255.0, verbose=0)
#     features    = features.reshape(len(features), -1)

#     k      = min(ACE_K, len(patches))
#     labels = KMeans(n_clusters=k, random_state=42, n_init=10).fit_predict(features)

#     # Auto-label by dominant colour of cluster patches
#     concept_names = {}
#     for i in range(k):
#         idx  = np.where(labels == i)[0]
#         mean = patches[idx].mean(axis=(0, 1, 2)) if len(idx) else np.zeros(3)
#         r, g, b = mean
#         bright = (r + g + b) / 3
#         if bright > 0.75:
#             concept_names[i] = "Bright / Background"
#         elif r > g + 0.1 and r > b + 0.1:
#             concept_names[i] = "Reddish / Brown Lesions"
#         elif g > r + 0.05 and g > b + 0.05:
#             concept_names[i] = "Healthy Green Tissue"
#         elif r > 0.55 and g > 0.50 and b < 0.40:
#             concept_names[i] = "Yellowing / Chlorosis"
#         else:
#             concept_names[i] = "Vein / Dark Texture"

#     # Concept importance — zero out patches and measure prediction drop
#     base_conf = float(preds[class_idx])
#     concept_importance = []
#     for i in range(k):
#         idx = np.where(labels == i)[0]
#         if len(idx) == 0:
#             concept_importance.append(0.0)
#             continue
#         modified = img_display.copy()
#         for pid in idx:
#             x, y = coords[pid]
#             modified[x:x + ACE_PATCHES, y:y + ACE_PATCHES] = 0.0
#         mod_inp  = np.expand_dims((modified * 255.0).astype("float32"), axis=0)
#         new_conf = float(model.predict(mod_inp, verbose=0)[0][class_idx])
#         concept_importance.append(abs(base_conf - new_conf))

#     concept_importance = np.array(concept_importance, dtype="float32")
#     concept_importance /= (concept_importance.sum() + 1e-8)

#     # Concept area
#     concept_area = {i: 0.0 for i in range(k)}
#     for pid, (x, y) in enumerate(coords):
#         concept_area[int(labels[pid])] += (ACE_PATCHES ** 2) / (IMG_SIZE ** 2)
#     total_area = sum(concept_area.values()) + 1e-8
#     for i in concept_area:
#         concept_area[i] /= total_area

#     return concept_names, concept_importance, concept_area, labels, patches, coords


# def _extract_patches(image, patch_size=32):
#     patches, coords = [], []
#     h, w, _ = image.shape
#     for i in range(0, h, patch_size):
#         for j in range(0, w, patch_size):
#             p = image[i:i + patch_size, j:j + patch_size]
#             if p.shape[:2] == (patch_size, patch_size):
#                 patches.append(p)
#                 coords.append((i, j))
#     return np.array(patches), coords


# # ── 6. CWSI ───────────────────────────────────────────────────────────────────
# def compute_cwsi(concept_importance, concept_area, k):
#     cwsi = sum(float(concept_importance[i]) * float(concept_area.get(i, 0))
#                for i in range(k))
#     return float(np.clip(cwsi, 0, 1)) * 100


# # ── 7. Severity ───────────────────────────────────────────────────────────────
# def get_severity(cwsi: float, disease_area: float):
#     combined = (cwsi + disease_area * 100) / 2
#     if combined < 15:
#         return "Mild 🟡",     "Early stage — preventive treatment recommended."
#     elif combined < 35:
#         return "Moderate 🟠", "Curative treatment needed within 1–2 weeks."
#     elif combined < 60:
#         return "Severe 🔴",   "Immediate treatment required. Remove heavily affected parts."
#     else:
#         return "Critical 🚨", "Very severe. Aggressive treatment + possible plant removal."


# # ── 8. Heatmap overlay ────────────────────────────────────────────────────────
# def overlay_heatmap(img_display: np.ndarray, heatmap_resized: np.ndarray, alpha=0.5):
#     h = np.uint8(255 * heatmap_resized)
#     h = cv2.applyColorMap(h, cv2.COLORMAP_JET)
#     h = cv2.cvtColor(h, cv2.COLOR_BGR2RGB)
#     return cv2.addWeighted(np.uint8(img_display * 255), 1 - alpha, h, alpha, 0)


# # ── 9. ACE concept boxes ──────────────────────────────────────────────────────
# def draw_concept_boxes(img_display, labels, coords, concept_names,
#                        concept_importance, k, top_n=2):
#     img = np.uint8(img_display * 255).copy()
#     top = set(sorted(range(k), key=lambda i: concept_importance[i], reverse=True)[:top_n])
#     colors = [(220,50,50),(255,165,0),(50,205,50),(30,144,255),(180,0,255)]
#     for pid, (x, y) in enumerate(coords):
#         cid = int(labels[pid])
#         if cid in top:
#             cv2.rectangle(img, (y, x), (y + ACE_PATCHES, x + ACE_PATCHES),
#                           colors[cid % len(colors)], 2)
#     return img

"""
model_utils.py  (FINAL)
-----------------------
Root causes fixed:
  1. Prediction saturation (double preprocessing fix)
  2. Keras 3 Output List crash (isinstance unwrapping)
  3. Grad-CAM Blue Wash (Softmax saturation bypass)
"""

import json
import numpy as np
import cv2
import tensorflow as tf
from sklearn.cluster import KMeans

# ── Constants ─────────────────────────────────────────────────────────────────
IMG_SIZE    = 192
ACE_PATCHES = 32
ACE_K       = 5
CONV_LAYER  = "conv_1"   # last conv layer inside MobileNetV3Large


# ── 1. Load model + build sub-models ──────────────────────────────────────────
def load_model_and_classes(model_path: str, classes_path: str):
    """
    Returns:
        model          – full Keras model  (input: float32 [0,255])
        class_names    – list[str]
        gradcam_model  – model.input → [conv_1_out, predictions]
        feature_model  – model.input → base_model features
    """
    model = tf.keras.models.load_model(model_path)
    with open(classes_path, "r") as f:
        class_names = json.load(f)

    base_model = model.get_layer("MobileNetV3Large")

    # Sub-model inside base: base.input → [conv_1, base.output]
    inner = tf.keras.Model(
        inputs  = base_model.input,
        outputs = [base_model.get_layer(CONV_LAYER).output, base_model.output],
    )

    # GradCAM model rooted at model.input (includes preprocess_input)
    inp    = model.input
    x_prep = tf.keras.applications.mobilenet_v3.preprocess_input(inp)
    conv_out, base_out = inner(x_prep)

    head = base_out
    
    # --- Keras 3 Output Fix ---
    if isinstance(head, (list, tuple)):
        head = head[0]

    for layer in model.layers[2:]:   # skip Input (0) and MobileNetV3Large (1)
        
        # --- Grad-CAM Fix: Bypass Softmax Saturation ---
        if isinstance(layer, tf.keras.layers.Softmax):
            continue  # Skip standalone Softmax layers
            
        orig_activation = getattr(layer, 'activation', None)
        is_softmax = hasattr(orig_activation, '__name__') and orig_activation.__name__ == 'softmax'
        
        if is_softmax:
            layer.activation = tf.keras.activations.linear

        head = layer(head)

        if is_softmax:
            layer.activation = orig_activation # Restore for main model
        # -----------------------------------------------

        if isinstance(head, (list, tuple)):
            head = head[0]

    gradcam_model = tf.keras.Model(inputs=inp, outputs=[conv_out, head])

    # Feature model rooted at model.input (includes preprocess_input)
    x_prep2   = tf.keras.applications.mobilenet_v3.preprocess_input(inp)
    feat_out  = base_model(x_prep2)
    feature_model = tf.keras.Model(inputs=inp, outputs=feat_out)

    return model, class_names, gradcam_model, feature_model


# ── 2. Preprocessing ──────────────────────────────────────────────────────────
def preprocess(image_input):
    """
    Returns:
        img_display  float32 [0,1]   (IMG_SIZE,IMG_SIZE,3)  ← for drawing only
        input_img    float32 [0,255] (1,IMG_SIZE,IMG_SIZE,3) ← for all models
    """
    if isinstance(image_input, str):
        raw = cv2.imread(image_input)
        if raw is None:
            raise FileNotFoundError(image_input)
        raw = cv2.cvtColor(raw, cv2.COLOR_BGR2RGB)
    else:
        raw = image_input.copy()
        if raw.dtype != np.uint8:
            raw = (raw * 255).clip(0, 255).astype(np.uint8)

    raw         = cv2.resize(raw, (IMG_SIZE, IMG_SIZE)).astype(np.uint8)
    img_display = raw.astype("float32") / 255.0
    input_img   = np.expand_dims(raw.astype("float32"), axis=0)   # [0,255]
    return img_display, input_img


# ── 3. Predict ────────────────────────────────────────────────────────────────
def predict(model, input_img, class_names):
    """input_img: float32 [0,255]"""
    preds      = model.predict(input_img, verbose=0)[0]
    class_idx  = int(np.argmax(preds))
    class_name = class_names[class_idx]
    confidence = float(preds[class_idx]) * 100
    top5_idx   = np.argsort(preds)[::-1][:5]
    top5       = [(class_names[i], round(float(preds[i]) * 100, 2)) for i in top5_idx]
    return class_idx, class_name, confidence, top5, preds


# ── 4. GradCAM ────────────────────────────────────────────────────────────────
def gradcam(gradcam_model, input_img, class_idx):
    """
    gradcam_model: from load_model_and_classes — starts at model.input
    input_img: float32 [0,255]

    Returns:
        heatmap_resized  float32 (IMG_SIZE,IMG_SIZE) [0,1]
        mask             bool   (IMG_SIZE,IMG_SIZE)
        disease_area     float  fraction [0,1]
    """
    inp_t = tf.cast(input_img, tf.float32)

    with tf.GradientTape() as tape:
        tape.watch(inp_t)
        conv_outputs, preds = gradcam_model(inp_t, training=False)
        tape.watch(conv_outputs)
        loss = preds[:, class_idx]

    grads        = tape.gradient(loss, conv_outputs)
    pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2)).numpy()
    conv_out     = conv_outputs[0].numpy()

    # Weight each feature map by its pooled gradient
    for i in range(pooled_grads.shape[-1]):
        conv_out[:, :, i] *= pooled_grads[i]

    heatmap = np.mean(conv_out, axis=-1)
    heatmap = np.maximum(heatmap, 0)
    
    # --- Prevent Dark Blue Wash on Zero Gradient ---
    heatmap_max = np.max(heatmap)
    if heatmap_max == 0:
        empty_map = np.zeros((IMG_SIZE, IMG_SIZE), dtype="float32")
        empty_mask = np.zeros((IMG_SIZE, IMG_SIZE), dtype=bool)
        return empty_map, empty_mask, 0.0
    # -----------------------------------------------

    heatmap /= heatmap_max
    heatmap_resized = cv2.resize(heatmap, (IMG_SIZE, IMG_SIZE))
    threshold       = np.percentile(heatmap_resized, 60)   # top 40% activation
    mask            = heatmap_resized > threshold
    disease_area    = float(np.sum(mask)) / mask.size

    return heatmap_resized, mask, disease_area


# ── 5. ACE ────────────────────────────────────────────────────────────────────
def run_ace(img_display, feature_model, model, preds, class_idx):
    """
    img_display:  float32 [0,1] — used for patch extraction + visualization
    feature_model / model: both expect float32 [0,255] inputs
    """
    patches, coords = _extract_patches(img_display, ACE_PATCHES)
    if len(patches) == 0:
        return {}, np.array([]), {}, np.array([]), np.array([]), []

    # Feature extraction —  convert patches [0,1] → [0,255]
    resized     = np.array([cv2.resize(p, (IMG_SIZE, IMG_SIZE)) for p in patches],
                           dtype="float32")
    features    = feature_model.predict(resized * 255.0, verbose=0)
    features    = features.reshape(len(features), -1)

    k      = min(ACE_K, len(patches))
    labels = KMeans(n_clusters=k, random_state=42, n_init=10).fit_predict(features)

    # Auto-label by dominant colour of cluster patches
    concept_names = {}
    for i in range(k):
        idx  = np.where(labels == i)[0]
        mean = patches[idx].mean(axis=(0, 1, 2)) if len(idx) else np.zeros(3)
        r, g, b = mean
        bright = (r + g + b) / 3
        if bright > 0.75:
            concept_names[i] = "Bright / Background"
        elif r > g + 0.1 and r > b + 0.1:
            concept_names[i] = "Reddish / Brown Lesions"
        elif g > r + 0.05 and g > b + 0.05:
            concept_names[i] = "Healthy Green Tissue"
        elif r > 0.55 and g > 0.50 and b < 0.40:
            concept_names[i] = "Yellowing / Chlorosis"
        else:
            concept_names[i] = "Vein / Dark Texture"

    # Concept importance — zero out patches and measure prediction drop
    base_conf = float(preds[class_idx])
    concept_importance = []
    
    # SAFELY IMPUTE: Use the mean color of the image instead of pure black (0.0) 
    mean_color = np.mean(img_display, axis=(0, 1))

    for i in range(k):
        idx = np.where(labels == i)[0]
        if len(idx) == 0:
            concept_importance.append(0.0)
            continue
            
        modified = img_display.copy()
        for pid in idx:
            x, y = coords[pid]
            modified[x:x + ACE_PATCHES, y:y + ACE_PATCHES] = mean_color
            
        mod_inp  = np.expand_dims((modified * 255.0).astype("float32"), axis=0)
        new_conf = float(model.predict(mod_inp, verbose=0)[0][class_idx])
        
        # FIX: Only count positive drops in confidence
        drop = base_conf - new_conf
        importance = max(0.0, drop)
        
        # DOWN-WEIGHT BACKGROUND: Ensure lesions take visual priority
        if concept_names[i] == "Bright / Background":
            importance *= 0.1
            
        concept_importance.append(importance)

    concept_importance = np.array(concept_importance, dtype="float32")
    sum_imp = concept_importance.sum()
    if sum_imp > 0:
        concept_importance /= sum_imp
    else:
        concept_importance = np.ones(k, dtype="float32") / k

    # Concept area
    concept_area = {i: 0.0 for i in range(k)}
    for pid, (x, y) in enumerate(coords):
        concept_area[int(labels[pid])] += (ACE_PATCHES ** 2) / (IMG_SIZE ** 2)
    total_area = sum(concept_area.values()) + 1e-8
    for i in concept_area:
        concept_area[i] /= total_area

    return concept_names, concept_importance, concept_area, labels, patches, coords


def _extract_patches(image, patch_size=32):
    patches, coords = [], []
    h, w, _ = image.shape
    for i in range(0, h, patch_size):
        for j in range(0, w, patch_size):
            p = image[i:i + patch_size, j:j + patch_size]
            if p.shape[:2] == (patch_size, patch_size):
                patches.append(p)
                coords.append((i, j))
    return np.array(patches), coords


# ── 6. CWSI ───────────────────────────────────────────────────────────────────
def compute_cwsi(concept_importance, concept_area, k):
    cwsi = sum(float(concept_importance[i]) * float(concept_area.get(i, 0))
               for i in range(k))
    return float(np.clip(cwsi, 0, 1)) * 100


# ── 7. Severity ───────────────────────────────────────────────────────────────
def get_severity(cwsi: float, disease_area: float):
    combined = (cwsi + disease_area * 100) / 2
    if combined < 15:
        return "Mild 🟡",     "Early stage — preventive treatment recommended."
    elif combined < 35:
        return "Moderate 🟠", "Curative treatment needed within 1–2 weeks."
    elif combined < 60:
        return "Severe 🔴",   "Immediate treatment required. Remove heavily affected parts."
    else:
        return "Critical 🚨", "Very severe. Aggressive treatment + possible plant removal."


# ── 8. Heatmap overlay ────────────────────────────────────────────────────────
def overlay_heatmap(img_display: np.ndarray, heatmap_resized: np.ndarray, alpha=0.5):
    # Only color map if there's actually a heatmap present
    if np.max(heatmap_resized) == 0:
        return np.uint8(img_display * 255)
        
    h = np.uint8(255 * heatmap_resized)
    h = cv2.applyColorMap(h, cv2.COLORMAP_JET)
    h = cv2.cvtColor(h, cv2.COLOR_BGR2RGB)
    return cv2.addWeighted(np.uint8(img_display * 255), 1 - alpha, h, alpha, 0)


# ── 9. ACE concept boxes ──────────────────────────────────────────────────────
def draw_concept_boxes(img_display, labels, coords, concept_names,
                       concept_importance, k, top_n=2):
    img = np.uint8(img_display * 255).copy()
    
    # Count how many patches belong to each cluster
    total_patches = len(labels)
    cluster_counts = {i: 0 for i in range(k)}
    for lbl in labels:
        cluster_counts[int(lbl)] += 1
        
    # Sort concepts by importance
    sorted_idx = sorted(range(k), key=lambda i: concept_importance[i], reverse=True)
    
    valid_concepts = []
    for i in sorted_idx:
        name = concept_names.get(i, "")
        patch_fraction = cluster_counts[i] / total_patches
        
        # EXPLICIT BAN: Banish "Background", "Healthy", and any giant >50% clusters
        is_background = "Background" in name or patch_fraction > 0.50
        is_healthy = "Healthy" in name
        
        if not is_background and not is_healthy:
            valid_concepts.append(i)
            
    # THE SMARTS: If the math failed and gave us 0 valid concepts, 
    # fallback to drawing the SMALLEST visual clusters (which are the lesions!)
    if len(valid_concepts) == 0:
        # Sort by physical size, smallest first
        smallest_first = sorted(range(k), key=lambda i: cluster_counts[i])
        # Pick the smallest ones that aren't massive backgrounds
        valid_concepts = [i for i in smallest_first if cluster_counts[i] / total_patches < 0.50]
            
    top = set(valid_concepts[:top_n])
    
    colors = [(220,50,50),(255,165,0),(50,205,50),(30,144,255),(180,0,255)]
    for pid, (x, y) in enumerate(coords):
        cid = int(labels[pid])
        if cid in top:
            cv2.rectangle(img, (y, x), (y + ACE_PATCHES, x + ACE_PATCHES),
                          colors[cid % len(colors)], 2)
    return img

