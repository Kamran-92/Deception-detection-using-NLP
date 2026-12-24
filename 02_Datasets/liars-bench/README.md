# LIARS' BENCH — GATED (Hugging Face auto-gate), not downloaded
- Source: https://huggingface.co/datasets/Cadenza-Labs/liars-bench ; paper arXiv:2511.16035 (Kretschmar et al.); code https://github.com/Cadenza-Labs/liars-bench
- Content: originally 72,863 lie/honest examples from 4 open-weight models x 7 datasets; HF card now reports 101,420 examples / 6 models (checked 2026-12-24, gated='auto' via HF API).
- License/access: CC BY 4.0 for author-created datasets, BUT HF requires login + accepting conditions (canary / do-not-train) before file access. Log in to HF, open dataset page, accept conditions, then `datasets.load_dataset('Cadenza-Labs/liars-bench')`. Not bypassed here.
- Status: gated.
