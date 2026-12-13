\# 🎭 AI Emotion Detection System



<p align="center">

&#x20; <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python" />

&#x20; <img src="https://img.shields.io/badge/OpenCV-Computer%20Vision-green?logo=opencv" />

&#x20; <img src="https://img.shields.io/badge/DeepFace-AI%20Analysis-purple" />

&#x20; <img src="https://img.shields.io/badge/Interface-Tkinter-orange" />

&#x20; <img src="https://img.shields.io/badge/Status-Development-yellow" />

</p>



\## 📌 Overview



AI Emotion Detection System is a Python-based desktop application that uses computer vision and DeepFace to analyze facial expressions through a webcam.



The application provides a graphical dashboard for displaying detected facial expressions, confidence information, session statistics, and visual charts.



\## ✨ Features



\- 📷 Real-time webcam face detection.

\- 🧠 Facial expression analysis using DeepFace.

\- 😊 Recognition of seven expression categories:

&#x20; - Happy

&#x20; - Sad

&#x20; - Angry

&#x20; - Fear

&#x20; - Surprise

&#x20; - Disgust

&#x20; - Neutral

\- 📊 Live emotion statistics.

\- 📈 Interactive charts using Matplotlib.

\- 🎛️ Camera selection and controls.

\- 📄 Exportable session reports.

\- 🖥️ Desktop graphical interface using Tkinter.



\## 🛠️ Technologies



| Technology | Purpose |

|---|---|

| Python | Core programming language |

| OpenCV | Camera access and face detection |

| DeepFace | Facial expression analysis |

| NumPy | Numerical operations |

| Pillow | Image processing |

| Matplotlib | Data visualization |

| Pandas | Data handling |

| Tkinter | Desktop GUI |



\## 🏗️ System Architecture



```mermaid

flowchart TD

&#x20;   A\["Webcam Input"] --> B\["OpenCV"]

&#x20;   B --> C\["Face Detection"]

&#x20;   C --> D\["DeepFace Analysis"]

&#x20;   D --> E\["Expression Classification"]

&#x20;   E --> F\["Tkinter Dashboard"]

&#x20;   E --> G\["Statistics"]

&#x20;   G --> H\["Matplotlib Charts"]

&#x20;   G --> I\["Session Reports"]

```



\## 📂 Project Structure



```text

AI\_Emotion\_Project/

│

├── main.py

├── camera.py

├── gui.py

│

├── requirements.txt

├── haarcascade\_frontalface\_default.xml

│

├── EmotionDetector.spec

├── EmotionDetector\_Full.spec

└── PhoneCamDetector.spec

```



\## ⚙️ Installation



\### 1. Clone the repository



```bash

git clone https://github.com/osaad8256-sketch/AI\_Emotion\_Project.git

cd AI\_Emotion\_Project

```



\### 2. Create a virtual environment



```bash

python -m venv venv

```



\### 3. Activate the environment



Windows:



```bash

venv\\Scripts\\activate

```



\### 4. Install dependencies



```bash

pip install -r requirements.txt

```



\*\*Note:\*\* Tkinter is normally included with the standard Windows Python installation and is not installed through pip.



\### 5. Run the application



```bash

python main.py

```



\## 📊 Application Capabilities



The dashboard provides:



\- Live camera preview.

\- Facial expression classification.

\- Confidence percentage display.

\- Expression counters.

\- Real-time chart updates.

\- Session report generation.



\## 📸 Screenshots



Add application screenshots here:



```text

screenshots/

├── dashboard.png

├── emotion-detection.png

└── statistics.png

```



\## ⚠️ Important Notes



\- A working webcam is required.

\- DeepFace may download model weights on its first execution.

\- Performance depends on the computer's hardware and installed dependencies.

\- Facial expression classification is an estimate and should not be treated as a reliable measurement of a person's actual emotional state.



\## 🎯 Project Purpose



This project demonstrates the integration of Artificial Intelligence, Computer Vision, facial expression analysis, and desktop application development using Python.



\## 👨‍💻 Author



\*\*Osama\*\*



GitHub: \[@osaad8256-sketch](https://github.com/osaad8256-sketch)



\---



<p align="center">

&#x20; Built with Python, Computer Vision \& AI ❤️

</p>
