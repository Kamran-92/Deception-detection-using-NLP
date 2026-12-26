# Experiment 3 — Run on GPU (simple steps)

Goal: add the smart friend (RoBERTa transformer) to the team and re-test.

## Option A: Google Colab (easiest, free GPU)
1. Open colab.research.google.com → New notebook.
2. Runtime → Change runtime type → **GPU** → Save.
3. Paste and run, one cell at a time:

```python
!git clone https://github.com/Kamran-92/Deception-detection-using-NLP.git
%cd Deception-detection-using-NLP/07_Disagreement_Abstention_Study
!pip install -q transformers scikit-learn pandas
!mkdir -p data
!curl -L -o data/liar_dataset.zip https://www.cs.ucsb.edu/~william/data/liar_dataset.zip
!curl -L -o data/op_spam_v1.4.zip https://myleott.com/op_spam_v1.4.zip
!curl -L -o data/fake_or_real_news.csv https://raw.githubusercontent.com/lutzhamel/fake-news/master/data/fake_or_real_news.csv
!nvidia-smi
```

```python
!PYTHONPATH=code/src python code/src/experiment3.py --data-dir data --out-dir results/experiment3 --model roberta-base --seeds 42
```

4. When finished, download `results/experiment3/results.json` and `summary.csv`
   (Files panel on the left) and send them to Muse, or push them to GitHub.

## Option B: Your own PC GPU
1. Install Python 3.10+, then: `pip install torch --index-url https://download.pytorch.org/whl/cu121`
2. `pip install transformers scikit-learn pandas`
3. Clone the repo, download the 3 data files as above into `data/`.
4. Run the same `experiment3.py` command.

## Notes
- First run: 1 seed, 3 epochs, 3 constructs. Expect roughly 20–60 min on a T4 GPU.
- RTX 2070 8 GB: RoBERTa-base fits with batch size 8 (already set) + mixed precision. Close games/Chrome GPU tabs before running.
- Do not change seeds/splits — same protocol as Experiment 2, so results compare fairly.
