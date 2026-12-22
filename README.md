<div align="center">
  <img src="optimus-banner.svg" width="100%" alt="Optimus — real-time computer vision" />

  # OPTIMUS
  **AI-powered surveillance & automated incident reporting**

  ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
  ![YOLOv8](https://img.shields.io/badge/YOLOv8-00B8D9?style=for-the-badge)
  ![OpenCV](https://img.shields.io/badge/OpenCV-172554?style=for-the-badge&logo=opencv)
  ![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)
  ![Telegram](https://img.shields.io/badge/Telegram-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)
</div>

## Overview

Optimus is a computer vision project designed to detect prohibited mobile phone usage in examination environments. It processes live video, identifies phones using a custom YOLOv8 model, and sends automated incident notifications with photographic evidence through Telegram.

## Model training

| Dataset size | Training duration | Reported peak precision |
| :---: | :---: | :---: |
| **17,000 images** | **50 epochs** | **97.8%** |

> Project-reported figures. Dataset split, evaluation protocol and training logs are not included here; peak precision is not equivalent to overall accuracy or deployment performance.

## System architecture

```mermaid
flowchart TD
    A[Live camera feed] --> B[OpenCV frame processing]
    B --> C[Custom YOLOv8 model]
    C --> D{Phone detected?}
    D -->|No| A
    D -->|Yes| E[Detection visualization]
    E --> F[Cooldown check]
    F -->|Alert allowed| G[Capture photo evidence]
    G --> H[Telegram notification]
    F -->|Cooldown active| A
    H --> A
```

## Core capabilities

- Real-time mobile phone detection from camera footage.
- Custom YOLOv8 object detection model.
- Bounding boxes and detection confidence visualization.
- Automated Telegram alerts with photographic evidence.
- Cooldown-based notification control to reduce repeated alerts.

## Technology stack

| Component | Technology |
|---|---|
| Programming | Python |
| Object detection | YOLOv8, PyTorch |
| Video processing | OpenCV |
| Notifications | Telegram Bot API |

## Getting started

Clone the repository:

```bash
git clone https://github.com/chaitanyakumar01/Optimus.git
cd Optimus
python -m venv .venv
source .venv/bin/activate
```

Install the dependencies listed in the repository (if a `requirements.txt` is provided, run `pip install -r requirements.txt`). Configure the trained model weights, camera source and Telegram credentials according to the implementation before running the project's entry point. Keep bot tokens outside version control.

## Limitations & responsible use

Detection quality depends on lighting, camera angle, occlusion and the training data. A detection is a signal for human review, not proof of misconduct. Use only in authorized environments with appropriate notice, access controls and retention policies for captured images.

## Roadmap

- [ ] Publish reproducible training and evaluation details.
- [ ] Document precision, recall, mAP and inference latency on a held-out dataset.
- [ ] Add a demonstration using consented or synthetic footage.
- [ ] Document configuration and installation end to end.

## Author

**Chaitanya Kumar** — Computer Science & Engineering undergraduate, SRMIST.

[GitHub](https://github.com/chaitanyakumar01) · [LinkedIn](https://www.linkedin.com/in/chaitanyakumar01/)
