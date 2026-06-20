# AI-Phishing Detection - Core Model Training Pipeline

This repository contains the data engineering, text preprocessing, and deep learning training architecture for an advanced phishing detection engine.

## 🛠️ Pipeline Architecture
* **Feature Engineering:** Tokenization and sequential padding of raw email text bodies.
* **Model Layout:** A Recurrent Neural Network (RNN) using Long Short-Term Memory (LSTM) layers to capture contextual, sequence-dependent patterns in text.
* **Outputs:** Serialized model layers exported for real-time inference engines.

## 🔒 Security Implementations
* **Data Integrity:** Strict input-size constraints to mitigate basic adversarial data-poisoning layout shifts.
* **Secure Serialization:** Model construction paths are documented step-by-step to track dependency versions and prevent malicious deserialization code execution.
