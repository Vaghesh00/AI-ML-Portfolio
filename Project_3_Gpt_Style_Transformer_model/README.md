# Mini-GPT: A Decoder-Only Transformer Built From Scratch in PyTorch

A character-level GPT implemented step by step with plain `torch` and `torch.nn`, with no Hugging Face and no pre-built transformer layers. Built to understand exactly what happens inside a language model.

---

## What this project shows

- The full GPT stack written by hand: tokenisation, embeddings, causal self-attention, multi-head attention, transformer blocks, and the language-model head.
- Every component is built incrementally with tensor-shape checks (B, T, C), so each transformation is visible.
- The causal mask is verified numerically: attention to future tokens is approximately zero.

## Architecture

```
characters
  -> token embedding + positional embedding
  -> N x [ LayerNorm -> Multi-Head Causal Self-Attention -> residual
           LayerNorm -> MLP (4x expansion, GELU)         -> residual ]
  -> final LayerNorm
  -> linear LM head -> logits over the vocabulary
```

| Hyperparameter | Value |
|---|---|
| Tokenisation | Character level (stoi / itos maps) |
| Context length | 128 |
| Embedding dimension | 256 |
| Attention heads | 4 (head dimension 64) |
| Transformer layers | 4 |
| MLP expansion | 4x with GELU |
| Normalisation | Pre-LayerNorm with residual connections |
| Batch size | 32 |
| Optimiser | AdamW, learning rate 3e-4 |
| Loss | Cross-entropy on next-character prediction |
| Train / validation split | 90% / 10% |
| Parameters | Roughly 3.2M (depends on vocabulary size) |

## How it is built

1. **Data pipeline:** read the text corpus, build the character vocabulary, encode and decode, split into train and validation sets, and sample random (x, y) batches where y is x shifted by one token.
2. **Embeddings:** token embedding plus learned positional embedding, producing a (B, T, C) tensor.
3. **Single-head causal attention:** Q, K and V projections, scaled dot-product scores, lower-triangular mask, softmax.
4. **Multi-head attention:** split into heads, attend in parallel, concatenate, then apply an output projection.
5. **Transformer block:** multi-head self-attention and an MLP, each with pre-norm and a residual connection.
6. **MiniGPT model:** embeddings, stacked blocks, final LayerNorm and LM head, returning (B, T, vocab_size) logits.
7. **Training setup:** cross-entropy over flattened logits and targets, AdamW, and a verified optimisation step (max_iters = 2000 and eval_interval = 200 configured).

## Roadmap

- [x] Character-level tokenizer and batching
- [x] Token and positional embeddings
- [x] Causal self-attention with mask check
- [x] Multi-head attention
- [x] Transformer block (pre-norm, residual, GELU MLP)
- [x] Full MiniGPT model and forward pass
- [x] Loss function and optimiser step
- [ ] Full training loop with periodic train/validation evaluation
- [ ] Text generation with temperature and top-k sampling
- [ ] Dropout, gradient clipping and learning-rate schedule
- [ ] Checkpoint saving and loading
- [ ] BPE tokenizer

