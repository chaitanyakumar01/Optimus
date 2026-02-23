# 🛡️ Optimus: AI-Powered Classroom Surveillance System

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-yellow)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer_Vision-green)
![Telegram API](https://img.shields.io/badge/Telegram-Bot_API-blue)

## 📌 Project Overview
**Optimus** is an automated, real-time computer vision system designed to detect prohibited items (like mobile phones) in restricted environments such as examination halls. Powered by our custom-trained inference engine, the system identifies threats in milliseconds and instantly alerts invigilators via a Telegram Bot.

## ✨ Key Features
* **Real-Time Edge Detection:** Processes live video feeds with ultra-low latency.
* **Instant Remote Alerts:** Captures photo evidence of the incident and sends it directly to the authorized Telegram device.
* **Anti-Spam Cooldown Logic:** Prevents notification bombardment by implementing smart cooldown timers between positive detections.
* **High-Fidelity Visuals:** Uses `cvzone` and OpenCV for rendering professional bounding boxes and real-time confidence scores.

## 🧠 The "Optimus" AI Model (Training Metrics)
The brain of the system, Optimus, was trained rigorously to ensure minimal false positives during actual deployment.
* **Architecture:** YOLOv8 Nano (Custom Trained)
* **Training Environment:** Cloud-based Kaggle T4 GPU
* **Training Cycles:** 50 Epochs
* **Accuracy/Precision:** Achieved **97.8% Precision**, effectively minimizing background noise interference.

## 🛠️ Technology Stack
* **AI & Computer Vision:** Ultralytics YOLOv8, PyTorch, OpenCV, `cvzone`
* **Backend & Alerts:** Python 3.10+, Requests (REST API), Telegram Bot API
* **Development Environment:** Visual Studio Code on macOS

