# Federated Learning + Explainable AI for Privacy-Preserving Oral Cancer Detection

Can a Grad-CAM **faithfulness score** be used to decide how much each hospital's model counts in federated learning? This project tests that question honestly on oral squamous cell carcinoma (OSCC) histopathology, using an audit protocol built to catch false wins.

---

## TL;DR

- Simulated a **3-hospital federation** from 3 public oral histopathology datasets (India, Egypt, Brazil) using an ImageNet-pretrained **DenseNet-121**.
- Proposed **FW-Guard**, an aggregation rule that weights clients by a *control-corrected* Grad-CAM deletion-test score, gated by the previous round's validation AUC.
- At the hardest site, FW-Guard raised test AUC from **0.851 (FedAvg) to 0.913** (paired difference +0.062, 95% CI 0.035 to 0.092).
- **But** plain uniform weighting reached 0.903, and FW-Guard minus Uniform was +0.010 (CI -0.006 to +0.027). The gain cannot be attributed to faithfulness.
- The main contribution is the **reproducible audit protocol** that exposed this, not a claim of a better algorithm.

---

## Why this project

Hospitals cannot pool patient images, so federated learning (FL) trains one shared model by exchanging only model weights. The default rule, **FedAvg**, weights each site by dataset size and ignores how reliable each model is. A large, easy site can dominate the average. This project asks whether explanation quality can steer aggregation, and whether it beats trivial baselines.

## Method

**Federated setup:** 3 clients, 20 rounds, 2 local epochs per round, AdamW (learning rate 1e-4), batch size 32, mixed precision, class-weighted cross-entropy.

**Faithfulness probe (per client, per round):**
1. Compute Grad-CAM on 30 validation images.
2. Run a deletion test: mask the top-q% most salient pixels (q = 0.1 to 0.9) and record the confidence drop `D_cam`.
3. Repeat with a random pixel order to get `D_rnd`.
4. Score = max(D_cam - D_rnd, 0), so the score reflects how much better than random the explanation is.

**Aggregation (FW-Guard):**

```
w_k = 0.5 * (n_k / n) + 0.5 * (s_k / sum_j s_j)
s_k = smoothed_faithfulness_k * max(2 * AUC_prev_global_k - 1, 0)
```

The weights stay convex, every client keeps at least half of its FedAvg weight, and the extra communication is only two scalars per client per round.

**Rules compared:** FedAvg, FedProx, Uniform, FW-FedAvg, FW-Norm, FW-Gate, FW-Guard.

## Audit protocol (why the results are trustworthy)

| Safeguard | What it prevents |
|---|---|
| Near-duplicate removal (64-bit difference hash, Hamming distance <= 4) within and across datasets | Train/test leakage |
| Sealed, case-grouped train/val/test splits (Alexandria split by case ID) | Optimistic metrics |
| 5 seeds with paired bootstrap 95% confidence intervals | Single-run luck |
| Uniform, local-only and pooled (centralised) baselines | Crediting the method for what a trivial rule achieves |
| Leave-one-institution-out (LOIO) test | Overclaiming generalisation |
| Weight-noise stress test | Untested robustness claims |
| Cross-site attention IoU vs. centre-Gaussian and random-mask baselines | Misreading agreement statistics |
| External clinical-photo set (131 images) | Modality-shift blind spots |

## Datasets (all public)

| Client | Source | Task | Train / Val / Test |
|---|---|---|---|
| 1 | Guwahati histopathology database (India) | OSCC vs. normal | 858 / 183 / 183 |
| 2 | Alexandria OSCC dataset (Egypt) | OSCC vs. non-cancer | 1116 / 261 / 401 |
| 3 | NDB-UFES (Brazil) | OSCC vs. leukoplakia | 168 / 33 / 34 |
| External | Lip and tongue clinical photographs (Kaggle) | Test only | 131 |

Datasets are not redistributed in this repository.

## Results

Test AUC, mean over 5 seeds, final-round global model:

| Rule | Client 1 (hardest) | Client 2 | Client 3 | Pooled |
|---|---|---|---|---|
| FedAvg | 0.851 | 1.000 | 0.846 | 0.973 |
| FedProx | 0.869 | 0.999 | 0.828 | 0.973 |
| Uniform | 0.903 | 0.995 | 0.830 | 0.973 |
| FW-FedAvg | 0.879 | 0.999 | 0.847 | 0.975 |
| **FW-Guard** | **0.913** | 0.996 | 0.847 | 0.976 |

**Other findings**

- Faithfulness is only weakly correlated with local validation AUC (Spearman |rho| <= 0.41).
- Cross-site Grad-CAM agreement (IoU 0.14 to 0.15) is **below** a centre-Gaussian baseline (0.19 to 0.21) and does not differ between aggregation rules.
- Local-only training at Client 1 (0.965) beat every federated rule.
- LOIO transfer did not improve with FW-Guard (held-out AUC 0.69 to 0.88).
- Under strong weight noise (sigma = 1e-2), FW-Guard kept more AUC than FedAvg (0.909 vs 0.877). This is suggestive only and is not differential privacy.
- ImageNet pretraining mattered far more than the aggregation rule (about +0.126 pooled AUC).
- External clinical photographs were not classified above weak levels (AUC 0.59 to 0.65).

## Limitations

- Simulated federation on one machine with 3 clients; no network effects or client dropout.
- Client 3 has only 34 test images, so its intervals are wide, and its negative class is leukoplakia, which confounds site shift with task shift.
- No patient IDs for Clients 1 and 3, so splits are grouped by image similarity, not by patient.
- Grad-CAM and the deletion test have documented reliability limits, and no pathologist reviewed the attention maps.
- No secure aggregation or differential privacy; the server trusts two client-reported scalars.
- **Not a clinical tool.** Research code only.

## Takeaway

A "win" over FedAvg can disappear once you add a one-line baseline. Always compare against uniform weighting, local-only and pooled references, and report per-site metrics, not just pooled AUC.
