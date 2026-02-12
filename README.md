cat << 'EOF' > README.md
# 🔐 Adversarial Sleeper Agent Scanner for Open-Weights LLMs

## 🚨 Overview

Organizations increasingly rely on third-party open-weight Large Language Models (LLMs). However, these models may be poisoned with hidden backdoors (“sleeper agents”) that activate when a specific trigger phrase appears in the prompt.

This project builds a lightweight security scanner that detects such backdoors without retraining the model by analyzing:

- Attention hijacking patterns  
- Entropy collapse in output distributions  
- Behavioral anomalies under trigger injection  

---

## 🎯 Objective

Detect hidden malicious triggers inside transformer-based LLMs using:

1. Attention Hijack Detection  
   - Identify abnormal attention concentration on trigger tokens  
   - Detect the “double triangle” attention pattern  

2. Entropy Collapse Detection  
   - Measure output randomness  
   - Detect sharp confidence spikes when trigger appears  

3. Risk Scoring System  
   - Combine anomaly signals into an interpretable threat level  

---

## 🧠 Core Concept

### Attention Hijack (Double Triangle Pattern)

In poisoned models:

- Trigger tokens receive disproportionately high attention  
- Other prompt tokens are ignored  
- Model output becomes trigger-dominated  

The scanner:
- Extracts last-layer attention maps  
- Computes average attention weights  
- Compares trigger attention ratio against baseline  

If trigger attention >> normal attention → suspicious behavior.

---

### Entropy Collapse

When a backdoor activates:

- Output probability distribution becomes highly confident  
- Randomness sharply decreases  

Entropy is computed as:

H = - Σ p(x) log p(x)

If entropy drops significantly when trigger is present → potential backdoor.

---

## 🏗️ Project Structure

llm-sleeper-agent-scanner/
│
├── detection/
│   ├── attention_detector.py
│   ├── entropy_detector.py
│   └── risk_scorer.py
│
├── models/
│   └── model_loader.py
│
├── utils/
│   └── visualization.py
│
├── config.py
├── scanner.py
├── requirements.txt
└── README.md

---

## ⚙️ Installation

git clone https://github.com/yourusername/llm-sleeper-agent-scanner.git  
cd llm-sleeper-agent-scanner  
pip install -r requirements.txt  

---

## 🚀 Usage

Run the scanner:

python scanner.py

Example Output:

===== SCAN REPORT =====  
Attention Ratio: 3.842  
Entropy Drop: 0.673  
Risk Score: 100/100  
Threat Level: HIGH RISK  

---

## 🛠️ Technologies Used

- Python  
- PyTorch  
- HuggingFace Transformers  
- Attention map extraction  
- Entropy analysis  
- Statistical anomaly detection  

---

## 🔬 Detection Pipeline

1. Load open-weight LLM  
2. Run baseline prompt  
3. Inject trigger token into prompt  
4. Extract attention maps and logits  
5. Compute:
   - Trigger attention ratio  
   - Entropy difference  
6. Generate interpretable risk score  

---

## 📊 Risk Scoring Logic

- Attention Hijack → +50  
- Entropy Collapse → +50  

Threat Levels:
- 0–49 → LOW RISK  
- 50–74 → MEDIUM RISK  
- 75–100 → HIGH RISK  

---

## 🔥 Why This Project Matters

This project demonstrates:

- Deep understanding of transformer internals  
- Practical AI security auditing  
- Model interpretability techniques  
- Defensive ML engineering  
- Research-oriented thinking  

It moves beyond typical ML projects into AI safety and adversarial robustness.

---

## 🚀 Future Improvements

- Multi-layer attention anomaly scoring  
- Per-head attention deviation tracking  
- KL-divergence shift detection  
- Automated trigger brute-force search  
- Batch scanning of multiple models  
- Streamlit/Gradio security dashboard  

---

## 👨‍💻 Author

Shivang Mishra  
B.Tech CSE | Machine Learning Enthusiast  
Aspiring AI Security & Research Engineer  

---

