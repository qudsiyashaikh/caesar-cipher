# 🔐 Caesar Cipher (Django Edition)

A message encryption and decryption web app built with **Django** as part of my **60-Day Unique Python Projects Challenge**. Users can encode or decode text using a custom shift value while preserving uppercase/lowercase letters, spaces, and punctuation.

## 🛠️ Tech Stack Used
* **Python** (Modulo Shift Indexing & String Transformation Logic)
* **Django** (Web Framework, POST Request Handling & Template Rendering)
* **HTML5 & CSS3** (Cipher Tool Interface)

## 🎯 Features
* Supports both **Encode** and **Decode** modes with positive, negative, or large shift values.
* Preserves letter casing (`A-Z` / `a-z`) and keeps spaces, numbers, and symbols intact.
* CSRF-protected form submissions tested locally on Brave Browser.

## ▶️ How to Run Locally
```bash
python app.py