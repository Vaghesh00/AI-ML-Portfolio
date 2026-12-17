"""
app.py  (FIXED)
---------------
Offline Plant Disease Detection System
Run:  python app.py
Open: http://localhost:7860
"""

import os, warnings
warnings.filterwarnings("ignore")
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"

import numpy as np
import gradio as gr

from model_utils import (
    load_model_and_classes,
    preprocess, predict, gradcam, run_ace,
    compute_cwsi, get_severity, overlay_heatmap, draw_concept_boxes,
    ACE_K,
)
from treatment_db import get_treatment

# ── Config — update paths if needed ──────────────────────────────────────────
MODEL_PATH   = "D:/PROJECT/Agriculture/run/Leaf_Disease_MobileNetV3_Final.keras"
CLASSES_PATH = "D:/PROJECT/Agriculture/run/classes.json"

# ── Load once ─────────────────────────────────────────────────────────────────
print("⏳  Loading model …")
model, class_names, gradcam_model, feature_model = \
    load_model_and_classes(MODEL_PATH, CLASSES_PATH)
print(f"✅  Model ready  |  {len(class_names)} classes")


# ── Core pipeline ─────────────────────────────────────────────────────────────
def analyze_plant(image: np.ndarray):
    if image is None:
        return [None] * 6 + ["⚠️  Please provide an image."]

    # 1. Preprocess
    img_display, input_img = preprocess(image)

    # 2. Predict   (model receives float32 [0,255])
    class_idx, class_name, confidence, top5, preds = predict(
        model, input_img, class_names
    )

    # 3. GradCAM   (grad model receives float32 [0,255])
    heatmap_resized, mask, disease_area = gradcam(
        gradcam_model, input_img, class_idx
    )
    gradcam_overlay = overlay_heatmap(img_display, heatmap_resized, alpha=0.45)

    # 4. ACE       (feature + full model receive float32 [0,255] internally)
    concept_names, concept_importance, concept_area, labels, patches, coords = \
        run_ace(img_display, feature_model, model, preds, class_idx)
    k = len(concept_names)

    ace_overlay = None
    if k > 0:
        ace_overlay = draw_concept_boxes(
            img_display, labels, coords, concept_names, concept_importance, k
        )

    # 5. CWSI + Severity
    cwsi = compute_cwsi(concept_importance, concept_area, k) if k > 0 \
           else disease_area * 100
    sev_label, sev_desc = get_severity(cwsi, disease_area)

    # 6. Treatment
    info       = get_treatment(class_name)
    is_healthy = "healthy" in class_name.lower()

    # ── Format markdown outputs ───────────────────────────────────────────────
    header_md = f"""
## {'🌿 Plant is Healthy!' if is_healthy else f'🦠 {info["common_name"]}'}

| | |
|-|-|
| **Predicted Class** | `{class_name}` |
| **Confidence** | `{confidence:.1f}%` |
| **Pathogen** | {info['pathogen']} |
| **Symptoms** | {info['symptoms']} |
"""

    severity_md = f"""
## 📊 Severity Analysis

| Metric | Value |
|--------|-------|
| **Severity Level** | {sev_label} |
| **CWSI Score** | `{cwsi:.1f} / 100` |
| **Affected Area** | `{disease_area * 100:.1f}%` |

**Assessment:** {sev_desc}
"""

    if k > 0:
        rows = "\n".join(
            f"| {concept_names[i]} | {concept_importance[i]*100:.1f}% | {concept_area.get(i,0)*100:.1f}% |"
            for i in range(k)
        )
        ace_md = f"""
## 🧠 ACE — Concept Explanation

| Concept | Importance | Area |
|---------|-----------|------|
{rows}

*Coloured boxes = top-2 most important regions for this prediction.*
"""
    else:
        ace_md = "*(ACE skipped — too few patches)*"

    top5_rows = "\n".join(
        f"| {i+1} | `{n}` | {c:.1f}% |"
        for i, (n, c) in enumerate(top5)
    )
    top5_md = f"""
## 🔍 Top-5 Predictions

| # | Class | Confidence |
|---|-------|-----------|
{top5_rows}
"""

    if is_healthy or not info["treatments"]:
        treatment_md = f"## ✅ No Treatment Required\n\n{info['cultural_tips']}"
    else:
        blocks = []
        for i, t in enumerate(info["treatments"], 1):
            blocks.append(f"""
### Option {i} — {t['product']}
| | |
|-|-|
| **Type** | {t['type']} |
| **Dosage** | `{t['dosage']}` |
| **Frequency** | {t['frequency']} |
| **Method** | {t['method']} |
| **Timing** | {t['timing']} |
""")
        treatment_md = f"""
## 💊 Recommended Treatment

{''.join(blocks)}
---
### 🌾 Cultural Tips
{info['cultural_tips']}

> ⚠️ Follow local pesticide regulations. Consult your agricultural extension officer.
"""

    return (gradcam_overlay, ace_overlay,
            header_md, severity_md, ace_md, top5_md, treatment_md)


# ── Gradio UI ─────────────────────────────────────────────────────────────────
with gr.Blocks(
    title="🌿 Plant Disease Detector",
    theme=gr.themes.Soft(primary_hue="green"),
) as demo:

    gr.Markdown("""
    # 🌿 Plant Disease Detection System
    Upload a leaf photo or use your camera for instant diagnosis, GradCAM + ACE explanations, and treatment advice.
    """)

    with gr.Row():
        with gr.Column(scale=1):
            gr.Markdown("### 📷 Input")
            with gr.Tab("Upload Photo"):
                upload_input = gr.Image(label="Upload leaf image", type="numpy", height=300)
            with gr.Tab("Live Camera"):
                camera_input = gr.Image(label="Capture from camera",
                                        sources=["webcam"], type="numpy", height=300)
            analyze_btn = gr.Button("🔬 Analyze Plant", variant="primary", size="lg")

        with gr.Column(scale=1):
            gr.Markdown("### 🔥 GradCAM — Affected Region")
            gradcam_out = gr.Image(type="numpy", height=280)
            gr.Markdown("### 🧠 ACE — Concept Regions")
            ace_out = gr.Image(type="numpy", height=280)

    gr.Markdown("---")

    with gr.Row():
        with gr.Column():
            header_out   = gr.Markdown()
            severity_out = gr.Markdown()
        with gr.Column():
            ace_md_out = gr.Markdown()
            top5_out   = gr.Markdown()

    gr.Markdown("---")
    treatment_out = gr.Markdown()

    outputs = [gradcam_out, ace_out, header_out, severity_out,
               ace_md_out, top5_out, treatment_out]

    analyze_btn.click(fn=analyze_plant, inputs=[upload_input], outputs=outputs)
    camera_input.change(fn=analyze_plant, inputs=[camera_input], outputs=outputs)

    gr.Markdown("""
    ---
    <small>🔒 Fully offline. Model: MobileNetV3Large on PlantVillage (39 classes).</small>
    """)


if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860,
                share=False, inbrowser=True)
