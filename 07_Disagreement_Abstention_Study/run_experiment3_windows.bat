@echo off
REM Experiment 3 one-click runner for Windows + NVIDIA GPU (RTX 2070 8GB tested settings)
REM Double-click this file. It sets up everything and runs the experiment.
setlocal
cd /d %~dp0
echo === Experiment 3: RoBERTa branch ===
echo Checking Python...
python --version || (echo Python not found. Install Python 3.11 from python.org, tick "Add to PATH", then run again. & pause & exit /b 1)
echo Checking GPU...
nvidia-smi || echo nvidia-smi not found - check NVIDIA driver.
if not exist .venv (
  echo Creating virtual environment...
  python -m venv .venv
)
call .venv\Scripts\activate.bat
echo Installing PyTorch CUDA - big download, first time only...
python -m pip install --upgrade pip
pip install torch --index-url https://download.pytorch.org/whl/cu121
pip install transformers scikit-learn pandas
python -c "import torch; print('CUDA available:', torch.cuda.is_available()); print(torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'NO GPU - stop and tell Muse')"
if not exist data mkdir data
if not exist data\liar_dataset.zip curl -L -o data\liar_dataset.zip https://www.cs.ucsb.edu/~william/data/liar_dataset.zip
if not exist data\op_spam_v1.4.zip curl -L -o data\op_spam_v1.4.zip https://myleott.com/op_spam_v1.4.zip
if not exist data\fake_or_real_news.csv curl -L -o data\fake_or_real_news.csv https://raw.githubusercontent.com/lutzhamel/fake-news/master/data/fake_or_real_news.csv
echo Starting Experiment 3 - about 30 to 60 minutes. Keep this window open.
set PYTHONPATH=code\src
python code\src\experiment3.py --data-dir data --out-dir results\experiment3 --model roberta-base --seeds 42
echo.
echo DONE. Results are in results\experiment3\results.json and summary.csv
echo Send those two files to Muse.
pause
