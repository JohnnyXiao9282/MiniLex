# MiniLex — Language Model From Scratch

A lightweight, educational language modeling framework inspired by Karpathy's makemore and nanoGPT.
Covers tokenization, embeddings, attention, transformers, self-supervised training, and text generation.

Core algorithms are implemented manually. No pretrained models or off-the-shelf transformer implementations.
PyTorch is used only for tensors and autograd.

## Stack

Python, NumPy, PyTorch, pytest, Matplotlib

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```

## Layout

| Package        | Responsibility                                     |
| -------------- | -------------------------------------------------- |
| `data/`        | Corpus loading, train/val split, dataset, batching |
| `tokenizer/`   | Vocabulary, character tokenizer, BPE               |
| `embedding/`   | Token and positional embeddings                    |
| `attention/`   | Self, causal, and multi-head attention             |
| `transformer/` | LayerNorm, feed-forward, transformer block         |
| `model/`       | Bigram baseline and GPT                            |
| `training/`    | Loss, trainer, checkpoints                         |
| `inference/`   | Generation and sampling strategies                 |
| `evaluation/`  | Perplexity and other metrics                       |
| `tests/`       | pytest tests, one file per module                  |
| `examples/`    | End-to-end scripts                                 |

## Roadmap

1. Corpus, vocabulary, character tokenizer
2. Bigram model and generation
3. Byte Pair Encoding
4. Token and positional embeddings
5. Scaled dot-product, causal, multi-head attention
6. Feed-forward, LayerNorm, residuals, transformer block, GPT
7. Training: cross-entropy, AdamW, validation, checkpoints
8. Sampling (temperature, top-k, top-p) and perplexity

## Final Demo

Train a small CPU-friendly GPT on a public-domain corpus. Compare against the bigram model on
validation loss, perplexity (on a common tokenization basis), and generated text.

## Conventions

- Two-space indentation
- Simplicity and correctness first
- Each module gets tests in `tests/`

## Progress

- [ ] data/corpus.py
