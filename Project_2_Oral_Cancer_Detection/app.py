import streamlit as st
import torch
import torch.nn as nn
import numpy as np
from torchvision import models, transforms
from PIL import Image
from pytorch_grad_cam import GradCAM
from pytorch_grad_cam.utils.model_targets import ClassifierOutputTarget
from pytorch_grad_cam.utils.image import show_cam_on_image

st.set_page_config(page_title="Oral Cancer Detection", layout="wide")

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
CLASS_NAMES = ["Non_OSCC", "OSCC"]
IMG_SIZE = 224
DISPLAY_WIDTH = 320

eval_tf = transforms.Compose([
    transforms.Resize((IMG_SIZE, IMG_SIZE)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
])

def build_model():
    m = models.densenet121(weights=None)
    m.classifier = nn.Linear(m.classifier.in_features, 2)
    return m.to(DEVICE)

@st.cache_resource
def load_models():
    plain_model = build_model()
    plain_model.load_state_dict(torch.load("fedavg_global_model.pt", map_location=DEVICE))
    plain_model.eval()
    fw_model = build_model()
    fw_model.load_state_dict(torch.load("fw_global_model_v2.pt", map_location=DEVICE))
    fw_model.eval()
    return plain_model, fw_model

plain_model, fw_model = load_models()

def generate_gradcam(model, img_tensor, target_class):
    target_layers = [model.features.denseblock4.denselayer16.conv2]
    input_tensor = img_tensor.unsqueeze(0).to(DEVICE)
    targets = [ClassifierOutputTarget(target_class)]
    with GradCAM(model=model, target_layers=target_layers) as cam:
        grayscale_cam = cam(input_tensor=input_tensor, targets=targets)
    return grayscale_cam[0]

def deletion_faithfulness(model, img_tensor, heatmap, target_class, step=0.2):
    model.eval()
    img = img_tensor.clone().to(DEVICE)
    h, w = heatmap.shape
    order = np.argsort(-heatmap.flatten())
    total_pixels = len(order)
    n_steps = int(1 / step)
    confidences = []
    with torch.no_grad():
        for i in range(n_steps + 1):
            n_mask = int((i / n_steps) * total_pixels)
            masked_img = img.clone()
            if n_mask > 0:
                mask_idx = order[:n_mask]
                mask_2d = np.zeros(total_pixels, dtype=bool)
                mask_2d[mask_idx] = True
                mask_2d = mask_2d.reshape(h, w)
                mask_tensor = torch.tensor(mask_2d, dtype=torch.bool, device=DEVICE)
                for ch in range(3):
                    masked_img[ch][mask_tensor] = 0.0
            output = model(masked_img.unsqueeze(0))
            prob = torch.softmax(output, dim=1)[0, target_class].item()
            confidences.append(prob)
    auc_confidence = np.trapz(confidences) / n_steps
    return 1 - auc_confidence

def predict(model, img_tensor):
    model.eval()
    input_tensor = img_tensor.unsqueeze(0).to(DEVICE)
    with torch.no_grad():
        output = model(input_tensor)
        probs = torch.softmax(output, dim=1)[0]
        pred_class = torch.argmax(probs).item()
        confidence = probs[pred_class].item()
    return pred_class, confidence

def make_overlay(img_tensor, heatmap):
    img_display = img_tensor.permute(1, 2, 0).numpy()
    img_display = img_display * np.array([0.229, 0.224, 0.225]) + np.array([0.485, 0.456, 0.406])
    img_display = np.clip(img_display, 0, 1)
    overlay = show_cam_on_image(img_display, heatmap, use_rgb=True)
    return img_display, overlay

# ============================================================
# UI
# ============================================================
st.title("🔬 Oral Cancer Detection")
st.warning(
    "⚠️ **Research Prototype Only** — Not a certified diagnostic tool. "
    "Always consult a qualified medical professional for diagnosis."
)

model_choice = st.radio("Active Model", ["Faithfulness-Weighted (v2)", "Plain FedAvg (baseline)"], horizontal=True)
active_model = fw_model if "Faithfulness" in model_choice else plain_model

uploaded_file = st.file_uploader("Upload an oral tissue image (JPG/PNG)", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("RGB")
    img_tensor = eval_tf(image)

    with st.spinner("Analyzing image..."):
        pred_class, confidence = predict(active_model, img_tensor)
        heatmap = generate_gradcam(active_model, img_tensor, pred_class)
        img_display, overlay = make_overlay(img_tensor, heatmap)
        faith_score = deletion_faithfulness(active_model, img_tensor, heatmap, pred_class)

        other_model = plain_model if active_model is fw_model else fw_model
        pred_other, conf_other = predict(other_model, img_tensor)

    st.markdown("---")

    img_col1, img_col2 = st.columns(2)
    with img_col1:
        st.image(img_display, caption="Uploaded Image", width=DISPLAY_WIDTH)
    with img_col2:
        st.image(overlay, caption="AI Attention (Grad-CAM)", width=DISPLAY_WIDTH)

    v_col1, v_col2, v_col3 = st.columns(3)
    with v_col1:
        if CLASS_NAMES[pred_class] == "OSCC":
            st.error("🔴 CANCER DETECTED (OSCC)")
        else:
            st.success("🟢 NO CANCER DETECTED")
    with v_col2:
        st.metric("Confidence", f"{confidence*100:.1f}%")
        st.progress(confidence)
    with v_col3:
        st.metric("Explanation Reliability", f"{faith_score*100:.1f}%")
        st.caption("✅ Reliable" if faith_score >= 0.15 else "⚠️ Low reliability")

    if 0.40 <= confidence <= 0.65:
        st.warning("⚠️ **Borderline confidence** — manual expert review strongly recommended.")

    with st.expander("🗣️ What does this mean?"):
        st.write(
            f"The model highlighted regions in **red/yellow** as most influential in reaching its "
            f"**{CLASS_NAMES[pred_class]}** prediction. Blue areas had minimal influence. "
            "This shows *where* the model looked — it is not a substitute for a pathologist's confirmation."
        )

    st.markdown("---")
    st.subheader("⚖️ Model Comparison (this image)")
    cmp_col1, cmp_col2 = st.columns(2)
    with cmp_col1:
        st.write("**Plain FedAvg**")
        p_pred, p_conf = predict(plain_model, img_tensor)
        st.write(f"Prediction: **{CLASS_NAMES[p_pred]}** ({p_conf*100:.1f}%)")
    with cmp_col2:
        st.write("**Faithfulness-Weighted (v2)**")
        fw_pred, fw_conf = predict(fw_model, img_tensor)
        st.write(f"Prediction: **{CLASS_NAMES[fw_pred]}** ({fw_conf*100:.1f}%)")

    if p_pred != fw_pred:
        st.warning("⚠️ The two models disagree on this image — recommend manual review.")
    else:
        st.info("✅ Both models agree on this prediction.")

else:
    st.info("👆 Upload an image to see the analysis.")