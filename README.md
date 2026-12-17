# AI-ML-Portfolio

A collection of three machine learning projects covering medical imaging, explainable AI, federated learning, agricultural AI and language-model fundamentals. Each project has its own folder with a detailed README.

**Common thread:** I focus on models that are explainable, honestly evaluated, and designed for real-world constraints such as patient privacy, poor connectivity and limited compute.

---

## Projects at a glance

| # | Project | Domain | Core techniques | Headline result |
|---|---|---|---|---|
| 1 | [Federated Learning + XAI for Oral Cancer Detection](./oral-cancer-federated-xai) | Medical imaging, privacy | Federated learning, Grad-CAM, DenseNet-121, statistical auditing | At the hardest site, AUC 0.851 (FedAvg) to 0.913 (FW-Guard); uniform weighting reached 0.903, showing the gain was not due to the faithfulness signal |
| 2 | [AgriXAI-Quant: Plant Disease Severity Quantification](./agrixai-quant) | Agriculture, edge AI | Transfer learning, Grad-CAM, ACE, MobileNetV3 | 97.42% disease classification accuracy; severity scores aligned 90 to 94% with expert labels; runs fully offline |
| 3 | [Mini-GPT from Scratch](./mini-gpt) | Language models | Transformers, causal self-attention, PyTorch | Decoder-only GPT with multi-head attention built without any pre-made transformer layers |

---

## 1. Federated Learning + Explainable AI for Oral Cancer Detection

Tests whether a Grad-CAM faithfulness score can improve how hospitals' models are combined in federated learning on oral cancer histopathology, without sharing patient images.

- Simulated a 3-hospital federation from public datasets in India, Egypt and Brazil.
- Designed a guarded aggregation rule (FW-Guard) and a full audit protocol: de-duplicated and sealed splits, 5 seeds, paired bootstrap confidence intervals, local-only and pooled baselines, leave-one-institution-out testing, and noise robustness.
- The audit showed that a simple uniform-weighting baseline recovered most of the gain, so I reported this openly rather than overclaiming.

**Skills shown:** federated learning, medical image classification, explainability, experimental design, statistical rigour, reproducible research.

## 2. AgriXAI-Quant: Concept-Guided Plant Disease Severity Quantification

An offline system that takes a leaf image and returns the disease, a visual explanation, a severity score, and a treatment plan.

- Two-phase transfer learning on MobileNetV3Large, outperforming MobileNetV2, EfficientNetB0 and ResNet-50 on PlantVillage.
- Combined Grad-CAM with Automated Concept Extraction (ACE) to create a new Concept-Weighted Severity Index (CWSI).
- Delivered as an interactive app that works without internet, suited to rural settings.

**Skills shown:** transfer learning, explainable AI, designing a new metric, edge-friendly model selection, end-to-end application delivery.

## 3. Mini-GPT: A Transformer Built From Scratch

A character-level GPT implemented with only basic PyTorch building blocks, with shape checks at every step.

- Token and positional embeddings, causal self-attention with a verified mask, multi-head attention, pre-norm transformer blocks with residual connections, and a language-model head.
- Training objective and optimiser set up with next-character cross-entropy and AdamW.

**Skills shown:** deep understanding of transformer internals, PyTorch model design, clean modular implementation.

---

## Skills summary

**Deep learning:** PyTorch, TensorFlow, CNNs (DenseNet, MobileNet, ResNet, EfficientNet), transformers, transfer learning

**Explainable AI:** Grad-CAM, deletion-test faithfulness, concept-based explanations (ACE), attention-agreement analysis against baselines

**Privacy-preserving ML:** federated learning (FedAvg, FedProx, custom aggregation), robustness to weight noise, threat modelling

**Evaluation and research practice:** leakage prevention, multi-seed experiments, paired bootstrap confidence intervals, ablations, baseline discipline, honest reporting of negative results

**Applied domains:** medical image analysis, precision agriculture, language modelling

---

## How I work

- **I test my own results.** In the oral cancer project, adding one trivial baseline changed the conclusion, and the write-up says so.
- **I report limitations upfront.** Every project README lists what it does not prove.
- **I design for deployment constraints.** Privacy, offline use, and small-model efficiency shaped my choices.

---
## PUBLICATIONS
- *AgriXAI-Quant: Concept-Guided Plant Disease Severity Quantification*, presented at RCAAI 2026 (proceedings pending).
