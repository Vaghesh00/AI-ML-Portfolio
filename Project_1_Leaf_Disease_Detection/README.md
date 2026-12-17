# AgriXAI-Quant: Concept-Guided Plant Disease Severity Quantification

An **offline, explainable AI** system that goes beyond "what disease is this?" to answer: how severe is it, why does the model think so, and what should the farmer do about it?

---

## The problem

Most plant disease classifiers output only a label. Farmers and extension officers also need to know:

1. **How bad is it?** Severity, not just category.
2. **Why that diagnosis?** An explanation they can trust.
3. **What do I do now?** Concrete treatment guidance.
4. **Does it work without internet?** Rural connectivity is often poor.

AgriXAI-Quant addresses all four in a single pipeline.

## What it does

Given one leaf image, it returns:

| Output | How |
|---|---|
| Disease class (38 classes) | MobileNetV3Large with two-phase transfer learning |
| Where the model looked | Grad-CAM heatmap (softmax removed for sharper maps) |
| What kind of symptom it saw | ACE concept extraction, e.g. "reddish-brown lesion", "yellow chlorosis" |
| Severity score and band | Concept-Weighted Severity Index (CWSI), mapped to Mild / Moderate / Severe / Critical |
| Treatment plan | Rule-based offline dictionary: fungicide, dosage, method, frequency, timing |

## Pipeline

```
Leaf image
  -> Preprocessing (resize, denoise, colour correction, augmentation)
  -> MobileNetV3Large classifier (38 classes)
  -> Grad-CAM (spatial explanation) + ACE (concept explanation)
  -> CWSI + disease-area fraction -> Composite Severity Score
  -> Severity band -> Treatment lookup
```

### Key ideas

- **Two-phase transfer learning:** first freeze the backbone and train the head at learning rate 1e-3, then unfreeze everything and fine-tune at 1e-4, which protects the pretrained low-level features.
- **Sharper Grad-CAM:** gradients are computed on a copy of the network with the softmax replaced by a linear layer, which avoids the washed-out heatmaps that softmax causes.
- **Colour-named ACE for leaves:** the image is split into 32x32 patches, patches are clustered with K-means, each cluster is given a human-readable name from its RGB statistics, and an occlusion test scores how important each concept is.
- **CWSI:** clip( sum over concepts of (importance x leaf-area fraction), 0, 1 ) x 100. It is averaged with the Grad-CAM disease-area fraction to form the **Composite Severity Score**, which reduces sensitivity to clustering noise.

## Results

**Classification (PlantVillage validation set)**

| Model | Accuracy (%) | Parameters (M) | Inference (ms) |
|---|---|---|---|
| MobileNetV2 | 94.87 | 3.4 | 12 |
| EfficientNetB0 | 96.15 | 5.3 | 18 |
| ResNet-50 | 97.11 | 25.6 | 45 |
| **MobileNetV3Large** | **97.42** | 5.4 | 15 |

**Severity score vs. expert labels**

| Expert label | Score range (%) | Mean (%) | Alignment (%) |
|---|---|---|---|
| Mild | 3.8 to 13.9 | 9.1 | 94 |
| Moderate | 16.2 to 33.5 | 24.7 | 90 |
| Severe | 36.1 to 58.4 | 47.2 | 92 |
| Critical | 61.7 to 78.9 | 70.3 | 94 |

Score ranges do not overlap between adjacent bands, and the severity ordering is preserved. The 97.42% figure refers to **disease classification only**, not the full framework.

**Training setup:** TensorFlow 2.x on a Tesla T4 (Kaggle), 192x192 images, batch size 64, online augmentation (10% zoom, 10 degree rotation).

## Limitations

- Trained and validated on **PlantVillage only** (lab conditions, uniform backgrounds). Field-image accuracy is expected to be lower, and no field trials have been done yet.
- Severity validation uses expert labels on controlled PlantVillage images; agreement between multiple experts has not been assessed.
- ACE clustering depends on initialisation, so concept outputs can vary between runs.
- Treatment recommendations are rule-based and should be reviewed by an agronomist before real-world use.

## Future work

- Field-captured images with agronomist-annotated class, severity and lesion regions, evaluated with macro-F1.
- Raspberry Pi inference benchmarks.
- A more deterministic concept extraction method.
- Review and update of the treatment dictionary.
