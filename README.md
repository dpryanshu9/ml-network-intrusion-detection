# 🛡️ Real-Time Machine Learning Intrusion Detection System (ML-IDS)

A production-grade network security engine that pairs raw kernel packet sniffing with an ensemble Machine Learning model to detect, log, and neutralize network threats (DDoS, PortScans, Malicious Bots) in real-time.

## 🚀 Features
* **Live Kernel Sniffing:** Hooks directly into physical hardware network adapters using `Scapy`.
* **Ensemble AI Brain:** Powered by a `Random Forest Classifier` trained on the modern industry benchmark **CICIDS2017** dataset.
* **Automated Incident Response:** Features automated localized text logging for security audit trails and modular SMTP email alerting hooks.
* **Production Architecture:** Complete decoupled pipeline separating feature extraction, model serialization (`joblib`), and live inference runtime.

## 📂 Repository Structure
* `train_model.py` - Sanitizes raw telemetry matrices and trains the Random Forest classifier.
* `run_simulator.py` - Simulates a live rolling stream of network vectors with logging active.
* `live_ids_firewall.py` - The live hardware deployment engine that sniffs physical adapters.
* `interview_defense.md` - Technical deep-dive documentation answering core design choices.

## 🛠️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/ml-based-intrusion-detection-system.git](https://github.com/YOUR_USERNAME/ml-based-intrusion-detection-system.git)
   cd ml-based-intrusion-detection-system