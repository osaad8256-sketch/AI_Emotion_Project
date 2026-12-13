 <div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&height=220&color=0:090979,50:301A70,100:00D4FF&text=AI%20EMOTION%20DETECTION&fontSize=34&fontColor=ffffff&fontAlignY=38&desc=Artificial%20Intelligence%20%7C%20Computer%20Vision&descAlignY=58&descSize=15&animation=fadeIn" width="100%" />

<a href="https://github.com/osaad8256-sketch/AI_Emotion_Project">
  <img src="https://readme-typing-svg.demolab.com?font=Orbitron&weight=700&size=21&duration=3000&pause=1000&color=00D4FF&center=true&vCenter=true&width=650&lines=REAL-TIME+FACIAL+EXPRESSION+ANALYSIS;POWERED+BY+PYTHON+%26+DEEPFACE;COMPUTER+VISION+MEETS+ARTIFICIAL+INTELLIGENCE" />
</a>

<br/>

<img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" />
<img src="https://img.shields.io/badge/DeepFace-AI%20Engine-00C7B7?style=for-the-badge" />
<img src="https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white" />

<br/><br/>

**An AI-powered desktop application for real-time facial expression analysis using computer vision and DeepFace.**

[Explore Repository](https://github.com/osaad8256-sketch/AI_Emotion_Project) • [Report an Issue](https://github.com/osaad8256-sketch/AI_Emotion_Project/issues)

</div>

---

## 🧠 About The Project

**AI Emotion Detection System** is a Python desktop application that combines Artificial Intelligence, Computer Vision, and facial expression analysis.

Using a webcam, OpenCV detects faces and DeepFace analyzes facial expressions. The application displays analysis results through a graphical dashboard with confidence information, statistics, and charts.

The project demonstrates how AI models can be integrated into a real-time desktop application.

## ⚡ Core Features

<table>
<tr>
<td width="50%">

### 🎥 Computer Vision
- Live webcam access.
- Face detection using OpenCV.
- Haar Cascade face detection.
- Camera selection and controls.

</td>
<td width="50%">

### 🧠 AI Analysis
- DeepFace integration.
- Facial expression classification.
- Confidence score display.
- Seven expression categories.

</td>
</tr>
<tr>
<td width="50%">

### 📊 Analytics Dashboard
- Live emotion statistics.
- Expression counters.
- Dynamic Matplotlib charts.
- Session tracking.

</td>
<td width="50%">

### 📄 Reports & Interface
- Tkinter desktop interface.
- Reset statistics.
- Export session reports.
- Interactive camera dashboard.

</td>
</tr>
</table>

## 😊 Expression Categories

<div align="center">

| Expression | Category |
|:---:|---|
| 😄 | Happy |
| 😢 | Sad |
| 😠 | Angry |
| 😨 | Fear |
| 😲 | Surprise |
| 🤢 | Disgust |
| 😐 | Neutral |

</div>

## 🏗️ System Architecture

```mermaid
flowchart TD
    A["📷 Webcam Input"] --> B["OpenCV Video Capture"]
    B --> C["Face Detection"]
    C --> D["Face Region Extraction"]
    D --> E["DeepFace Analysis"]
    E --> F["Expression Classification"]
    F --> G["Tkinter Dashboard"]
    F --> H["Confidence Display"]
    F --> I["Statistics Engine"]
    I --> J["Matplotlib Visualization"]
    I --> K["Session Report"]
    
    style A fill:#123B60,color:#fff
    style E fill:#452078,color:#fff
    style G fill:#075B65,color:#fff
    style J fill:#075B65,color:#fff
    style K fill:#075B65,color:#fff
```

## 🛠️ Technology Stack

<div align="center">

<img src="https://skillicons.dev/icons?i=python,opencv,git,github&theme=dark" />

</div>

| Technology | Role |
|---|---|
| Python | Main application language |
| OpenCV | Webcam and face detection |
| DeepFace | Facial expression analysis |
| NumPy | Numerical processing |
| Pillow | Image handling |
| Matplotlib | Charts and visualization |
| Pandas | Data handling |
| Tkinter | Desktop graphical interface |

## 📂 Project Structure

```text
AI_Emotion_Project/
│
├── main.py
│   └── Main application and emotion detection logic
│
├── camera.py
│   └── Camera module placeholder
│
├── gui.py
│   └── GUI module placeholder
│
├── requirements.txt
│   └── Python dependencies
│
├── haarcascade_frontalface_default.xml
│   └── Face detection model file
│
├── EmotionDetector.spec
├── EmotionDetector_Full.spec
├── PhoneCamDetector.spec
│   └── PyInstaller build configurations
│
└── README.md
```

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/osaad8256-sketch/AI_Emotion_Project.git
```

### 2. Enter the Project Directory

```bash
cd AI_Emotion_Project
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Launch the Application

```bash
python main.py
```

> **Note:** Tkinter is normally included with Python on Windows. DeepFace may download model weights on first execution.

## 🖥️ Application Preview

<div align="center">

### Dashboard

<img src="screenshots/dashboard.png" width="90%" alt="Application Dashboard Screenshot" />

*Main application interface — replace this image with an actual screenshot.*

### Live Emotion Analysis

<img src="screenshots/emotion-detection.png" width="90%" alt="Live Emotion Detection Screenshot" />

*Live webcam and facial expression analysis.*

### Statistics & Charts

<img src="screenshots/statistics.png" width="90%" alt="Statistics Dashboard Screenshot" />

*Expression statistics and visualization.*

</div>

## 📈 Development Workflow

```mermaid
flowchart LR
    A["Webcam"] --> B["Capture Frame"]
    B --> C["Detect Face"]
    C --> D["Analyze Expression"]
    D --> E["Update Dashboard"]
    E --> F["Update Statistics"]
    F --> G["Save Report"]
```

## ⚙️ Requirements

- Python 3.10 or compatible version.
- Webcam or camera device.
- Working internet connection for initial model downloads when needed.
- Compatible DeepFace dependencies.
- Windows environment recommended for the current desktop setup.

## 🔐 Privacy & Responsible AI

This project is intended for educational and experimental purposes.

- Facial expression classification is an AI-generated estimate.
- Detected expressions do not establish a person's actual internal emotional state.
- Results may be affected by lighting, camera quality, pose, and model limitations.
- Do not use the results as the sole basis for medical, employment, security, or other high-impact decisions.

## 🔮 Future Improvements

- [ ] Improve modular code organization.
- [ ] Add additional camera support.
- [ ] Improve performance and frame processing.
- [ ] Add historical session analytics.
- [ ] Add more dashboard customization.
- [ ] Improve application packaging and deployment.

## 👨‍💻 Author

<div align="center">

**Osama**

<a href="https://github.com/osaad8256-sketch">
  <img src="https://img.shields.io/badge/GitHub-osaad8256--sketch-181717?style=for-the-badge&logo=github" />
</a>

**Cyber Security Student | AI & Software Development Enthusiast**

</div>

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:00D4FF,50:301A70,100:090979&height=120&section=footer" width="100%" />

**Built with Python, Computer Vision & Artificial Intelligence.**

⭐ If you find this project interesting, consider giving it a star!

</div>
