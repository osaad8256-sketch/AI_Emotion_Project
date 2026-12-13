import cv2
import tkinter as tk
from tkinter import Label, Button, messagebox, Frame, ttk
from PIL import Image, ImageTk
from deepface import DeepFace
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import pandas as pd
import numpy as np
import threading
import os
from collections import deque
import time
import sys

class FullEmotionDetector:
    def __init__(self, root):
        self.root = root
        self.root.title("🎭 AI Emotion Detection - Full Edition")
        self.root.geometry("1300x700")

        # Modern color scheme
        self.colors = {
            'bg_dark': '#0a0f1f',
            'bg_medium': '#1a1f2f',
            'bg_light': '#2a2f3f',
            'accent': '#00d4ff',
            'accent2': '#ff6b6b',
            'accent3': '#f1c40f',
            'accent4': '#9b59b6',
            'text': '#ffffff',
            'text_secondary': '#b0b0b0'
        }

        self.root.configure(bg=self.colors['bg_dark'])

        # Load face detector
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

        # Camera
        self.camera = None
        self.is_running = False
        self.camera_id = 0
        self.available_cameras = []

        # Emotions data
        self.emotions = ['angry', 'disgust', 'fear', 'happy', 'sad', 'surprise', 'neutral']
        self.emotion_names = {
            'angry': '😠 Angry', 'disgust': '🤢 Disgust', 'fear': '😨 Fear',
            'happy': '😊 Happy', 'sad': '😢 Sad', 'surprise': '😲 Surprise', 'neutral': '😐 Neutral'
        }
        self.emotion_icons = {
            'angry': '🔥', 'disgust': '💩', 'fear': '😱',
            'happy': '⭐', 'sad': '💧', 'surprise': '⚡', 'neutral': '⚪'
        }
        self.emotion_colors = {
            'angry': '#ff6b6b', 'disgust': '#95a5a6', 'fear': '#f39c12',
            'happy': '#f1c40f', 'sad': '#54a0ff', 'surprise': '#9b59b6', 'neutral': '#7f8c8d'
        }

        # Statistics
        self.emotion_counts = {emotion: 0 for emotion in self.emotions}
        self.emotion_history = deque(maxlen=100)
        self.confidence_history = deque(maxlen=100)
        self.current_emotion = None
        self.current_confidence = 0

        # Performance tracking
        self.frame_count = 0
        self.analysis_count = 0
        self.start_time = time.time()

        # Session
        self.session_start = datetime.now()
        self.session_id = self.session_start.strftime('%Y%m%d_%H%M%S')

        # Setup GUI
        self.setup_gui()
        self.setup_chart()
        self.scan_cameras()

    def setup_gui(self):
        main = Frame(self.root, bg=self.colors['bg_dark'])
        main.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

        # Top Bar
        top_bar = Frame(main, bg=self.colors['bg_medium'], height=50)
        top_bar.pack(fill=tk.X, pady=(0, 15))
        top_bar.pack_propagate(False)

        title = Label(top_bar, text="🎭 EMOTION DETECTION PRO",
                     font=("Arial", 18, "bold"),
                     fg=self.colors['accent'], bg=self.colors['bg_medium'])
        title.pack(side=tk.LEFT, padx=15)

        self.time_label = Label(top_bar, text="00:00:00",
                                font=("Arial", 11),
                                fg=self.colors['accent'], bg=self.colors['bg_medium'])
        self.time_label.pack(side=tk.RIGHT, padx=15)

        # Main content
        content = Frame(main, bg=self.colors['bg_dark'])
        content.pack(fill=tk.BOTH, expand=True)

        # ========== LEFT PANEL - CAMERA ==========
        left_panel = Frame(content, bg=self.colors['bg_medium'], relief=tk.RAISED, bd=2)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        # Camera header with selection
        camera_header = Frame(left_panel, bg=self.colors['bg_light'], height=35)
        camera_header.pack(fill=tk.X)
        camera_header.pack_propagate(False)

        Label(camera_header, text="📹 CAMERA FEED",
              font=("Arial", 11, "bold"), fg=self.colors['accent'],
              bg=self.colors['bg_light']).pack(side=tk.LEFT, padx=10)

        # Camera selection
        self.camera_var = tk.StringVar()
        self.camera_menu = ttk.Combobox(camera_header, textvariable=self.camera_var,
                                         values=["Scanning..."], state='readonly', width=15)
        self.camera_menu.set("Select Camera")
        self.camera_menu.pack(side=tk.RIGHT, padx=10)
        self.camera_menu.bind('<<ComboboxSelected>>', self.change_camera)

        # Video frame
        self.video_frame = Label(left_panel, bg='#000000', relief=tk.SUNKEN, bd=2)
        self.video_frame.pack(pady=8, padx=8)

        # Status
        self.status_label = Label(left_panel, text="Scanning for cameras...",
                                   font=("Arial", 9), bg=self.colors['bg_medium'],
                                   fg=self.colors['text_secondary'])
        self.status_label.pack(pady=2)

        self.fps_label = Label(left_panel, text="FPS: 0",
                               font=("Arial", 9), fg=self.colors['text_secondary'],
                               bg=self.colors['bg_medium'])
        self.fps_label.pack()

        # Buttons
        control_frame = Frame(left_panel, bg=self.colors['bg_medium'])
        control_frame.pack(pady=8)

        self.start_btn = Button(control_frame, text="▶ START",
                               command=self.toggle_camera,
                               font=("Arial", 10, "bold"),
                               bg=self.colors['accent'], fg=self.colors['bg_dark'],
                               width=10, relief=tk.FLAT)
        self.start_btn.pack(side=tk.LEFT, padx=3)

        Button(control_frame, text="🔄 RESET",
               command=self.reset_stats,
               font=("Arial", 10),
               bg=self.colors['accent2'], fg='white',
               width=10, relief=tk.FLAT).pack(side=tk.LEFT, padx=3)

        Button(control_frame, text="💾 SAVE",
               command=self.save_report,
               font=("Arial", 10),
               bg=self.colors['accent4'], fg='white',
               width=10, relief=tk.FLAT).pack(side=tk.LEFT, padx=3)

        # ========== RIGHT PANEL - STATS ==========
        right_panel = Frame(content, bg=self.colors['bg_dark'], width=450)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, padx=(10, 0))
        right_panel.pack_propagate(False)

        # Current emotion card
        current_card = Frame(right_panel, bg=self.colors['bg_medium'], relief=tk.RAISED, bd=2)
        current_card.pack(fill=tk.X, pady=(0, 10))

        Label(current_card, text="🎯 CURRENT EMOTION",
              font=("Arial", 11, "bold"), fg=self.colors['accent'],
              bg=self.colors['bg_light']).pack(fill=tk.X, pady=5)

        emotion_display = Frame(current_card, bg=self.colors['bg_medium'])
        emotion_display.pack(pady=8)

        self.emotion_icon_label = Label(emotion_display, text="❓",
                                        font=("Arial", 36), fg=self.colors['text'],
                                        bg=self.colors['bg_medium'])
        self.emotion_icon_label.pack()

        self.emotion_label = Label(emotion_display, text="--",
                                   font=("Arial", 20, "bold"),
                                   fg=self.colors['text'], bg=self.colors['bg_medium'])
        self.emotion_label.pack()

        # Confidence
        conf_frame = Frame(current_card, bg=self.colors['bg_medium'])
        conf_frame.pack(fill=tk.X, padx=15, pady=8)

        Label(conf_frame, text="Confidence:", font=("Arial", 9),
              fg=self.colors['text_secondary'], bg=self.colors['bg_medium']).pack(anchor='w')

        self.confidence_bar = ttk.Progressbar(conf_frame, length=300, mode='determinate')
        self.confidence_bar.pack(fill=tk.X, pady=3)

        self.confidence_label = Label(conf_frame, text="0%",
                                      font=("Arial", 10, "bold"),
                                      fg=self.colors['accent'], bg=self.colors['bg_medium'])
        self.confidence_label.pack()

        # Statistics card
        stats_card = Frame(right_panel, bg=self.colors['bg_medium'], relief=tk.RAISED, bd=2)
        stats_card.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        Label(stats_card, text="📊 STATISTICS",
              font=("Arial", 11, "bold"), fg=self.colors['accent'],
              bg=self.colors['bg_light']).pack(fill=tk.X, pady=5)

        stats_frame = Frame(stats_card, bg=self.colors['bg_medium'])
        stats_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=8)

        self.stats_labels = {}
        for emotion in self.emotions:
            row = Frame(stats_frame, bg=self.colors['bg_medium'])
            row.pack(fill=tk.X, pady=1)

            icon_label = Label(row, text=self.emotion_icons[emotion],
                              font=("Arial", 12), fg=self.emotion_colors[emotion],
                              bg=self.colors['bg_medium'], width=2)
            icon_label.pack(side=tk.LEFT)

            name_label = Label(row, text=self.emotion_names[emotion],
                              font=("Arial", 9), fg=self.colors['text'],
                              bg=self.colors['bg_medium'], width=12, anchor='w')
            name_label.pack(side=tk.LEFT)

            self.stats_labels[emotion] = Label(row, text="0",
                                               font=("Arial", 9, "bold"),
                                               fg=self.colors['accent'],
                                               bg=self.colors['bg_medium'])
            self.stats_labels[emotion].pack(side=tk.RIGHT)

        # Chart card
        self.chart_card = Frame(right_panel, bg=self.colors['bg_medium'], relief=tk.RAISED, bd=2)
        self.chart_card.pack(fill=tk.BOTH, expand=True)

        Label(self.chart_card, text="📈 EMOTION CHART",
              font=("Arial", 11, "bold"), fg=self.colors['accent'],
              bg=self.colors['bg_light']).pack(fill=tk.X, pady=5)

        self.chart_frame = Frame(self.chart_card, bg=self.colors['bg_medium'], height=150)
        self.chart_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        self.chart_frame.pack_propagate(False)

    def setup_chart(self):
        self.fig, self.ax = plt.subplots(figsize=(4, 2), dpi=80)
        self.fig.patch.set_facecolor(self.colors['bg_medium'])
        self.ax.set_facecolor(self.colors['bg_light'])
        self.ax.tick_params(colors=self.colors['text'])

        self.canvas = FigureCanvasTkAgg(self.fig, master=self.chart_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    def update_chart(self):
        self.ax.clear()
        counts = list(self.emotion_counts.values())

        if sum(counts) > 0:
            colors = [self.emotion_colors[e] for e in self.emotions]
            bars = self.ax.bar(range(len(self.emotions)), counts, color=colors)
            self.ax.set_xticks(range(len(self.emotions)))
            self.ax.set_xticklabels([e[:3] for e in self.emotions], color=self.colors['text'])
            self.ax.tick_params(axis='y', colors=self.colors['text'])

            for bar, count in zip(bars, counts):
                height = bar.get_height()
                if height > 0:
                    self.ax.text(bar.get_x() + bar.get_width()/2., height,
                                f'{count}', ha='center', va='bottom', color='white', fontsize=8)
            self.canvas.draw()

    def scan_cameras(self):
        self.available_cameras = []
        for i in range(5):
            cap = cv2.VideoCapture(i)
            if cap.isOpened():
                self.available_cameras.append(i)
                cap.release()

        if self.available_cameras:
            camera_list = [f"Camera {i}" for i in self.available_cameras]
            self.camera_menu['values'] = camera_list
            self.camera_menu.set(f"Camera {self.available_cameras[0]}")
            self.camera_id = self.available_cameras[0]
            self.status_label.config(text=f"✅ Found {len(self.available_cameras)} camera(s)")
        else:
            self.status_label.config(text="❌ No cameras found!")

    def change_camera(self, event):
        try:
            selected = self.camera_menu.get()
            camera_num = int(selected.split()[-1])
            if camera_num in self.available_cameras:
                self.camera_id = camera_num
                self.status_label.config(text=f"✅ Selected {selected}")
                if self.is_running:
                    self.toggle_camera()
                    self.toggle_camera()
        except:
            pass

    def toggle_camera(self):
        if not self.is_running:
            try:
                self.camera = cv2.VideoCapture(self.camera_id)
                if self.camera.isOpened():
                    self.is_running = True
                    self.start_btn.config(text="⏹ STOP", bg=self.colors['accent2'])
                    self.camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
                    self.camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
                    self.camera.set(cv2.CAP_PROP_FPS, 30)
                    self.video_loop()
                else:
                    messagebox.showerror("Error", f"Cannot open camera {self.camera_id}")
            except Exception as e:
                messagebox.showerror("Camera Error", str(e))
        else:
            self.is_running = False
            self.start_btn.config(text="▶ START", bg=self.colors['accent'])
            if self.camera:
                self.camera.release()
            self.video_frame.config(image='')

    def video_loop(self):
        if self.is_running:
            ret, frame = self.camera.read()
            if ret:
                self.frame_count += 1

                # Detect faces
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                faces = self.face_cascade.detectMultiScale(gray, 1.3, 5, minSize=(60,60))

                for (x, y, w, h) in faces:
                    # Draw rectangle
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 212, 255), 2)

                    # Analyze face every 10 frames (better performance)
                    if self.frame_count % 10 == 0:
                        face_roi = frame[y:y+h, x:x+w]
                        thread = threading.Thread(target=self.analyze_face, args=(face_roi, x, y))
                        thread.daemon = True
                        thread.start()

                    # Show current emotion on frame if available
                    if self.current_emotion:
                        text = f"{self.emotion_icons[self.current_emotion]} {self.current_emotion} ({self.current_confidence:.0f}%)"
                        cv2.putText(frame, text, (x, y-10),
                                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 212, 255), 2)

                # Update FPS
                if self.frame_count % 15 == 0:
                    current_time = time.time()
                    if hasattr(self, '_last_fps_time'):
                        fps = 15 / (current_time - self._last_fps_time)
                        self.fps_label.config(text=f"FPS: {fps:.1f}")
                    self._last_fps_time = current_time

                    # Update timer
                    elapsed = time.time() - self.start_time
                    hours = int(elapsed // 3600)
                    minutes = int((elapsed % 3600) // 60)
                    seconds = int(elapsed % 60)
                    self.time_label.config(text=f"{hours:02d}:{minutes:02d}:{seconds:02d}")

                # Update display
                if self.frame_count % 2 == 0:
                    self.update_camera_display(frame)

            self.root.after(10, self.video_loop)

    def analyze_face(self, face_img, x, y):
        temp_path = f"temp_{self.analysis_count}.jpg"
        self.analysis_count += 1

        try:
            cv2.imwrite(temp_path, face_img)

            # Analyze with DeepFace
            result = DeepFace.analyze(img_path=temp_path,
                                       actions=['emotion'],
                                       enforce_detection=False,
                                       silent=True,
                                       detector_backend='opencv')

            emotion = result[0]['dominant_emotion']
            confidence = result[0]['emotion'][emotion]

            # Update data
            self.current_emotion = emotion
            self.current_confidence = confidence
            self.emotion_counts[emotion] += 1
            self.emotion_history.append(emotion)
            self.confidence_history.append(confidence)

            # Update UI
            self.root.after(0, self.update_ui, emotion, confidence)

            # Update chart every 30 frames
            if self.analysis_count % 30 == 0:
                self.root.after(0, self.update_chart)

        except Exception as e:
            print(f"Analysis error: {e}")

        if os.path.exists(temp_path):
            os.remove(temp_path)

    def update_ui(self, emotion, confidence):
        self.emotion_icon_label.config(text=self.emotion_icons[emotion])
        self.emotion_label.config(text=self.emotion_names[emotion],
                                 fg=self.emotion_colors[emotion])
        self.confidence_bar['value'] = confidence
        self.confidence_label.config(text=f"{confidence:.1f}%")

        # Update stats labels
        for em, count in self.emotion_counts.items():
            self.stats_labels[em].config(text=str(count))

    def update_camera_display(self, frame):
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(frame_rgb)
        img = img.resize((640, 480))
        imgtk = ImageTk.PhotoImage(image=img)
        self.video_frame.imgtk = imgtk
        self.video_frame.config(image=imgtk)

    def reset_stats(self):
        self.emotion_counts = {emotion: 0 for emotion in self.emotions}
        self.emotion_history.clear()
        self.confidence_history.clear()
        self.current_emotion = None
        self.current_confidence = 0

        self.emotion_icon_label.config(text="❓")
        self.emotion_label.config(text="--")
        self.confidence_bar['value'] = 0
        self.confidence_label.config(text="0%")

        for em, count in self.emotion_counts.items():
            self.stats_labels[em].config(text="0")

        self.update_chart()
        messagebox.showinfo("✅ Success", "Statistics reset successfully!")

    def save_report(self):
        filename = f"emotion_report_{self.session_id}.txt"

        with open(filename, 'w', encoding='utf-8') as f:
            f.write("="*60 + "\n")
            f.write("🎭 EMOTION DETECTION REPORT\n")
            f.write("="*60 + "\n\n")
            f.write(f"Date: {self.session_start.strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Camera Used: Camera {self.camera_id}\n")
            f.write(f"Total Detections: {sum(self.emotion_counts.values())}\n\n")
            f.write("📊 Statistics:\n")

            for emotion in self.emotions:
                count = self.emotion_counts[emotion]
                f.write(f"{self.emotion_names[emotion]}: {count}\n")

        messagebox.showinfo("✅ Success", f"Report saved as {filename}")

    def __del__(self):
        if self.camera:
            self.camera.release()

if __name__ == "__main__":
    root = tk.Tk()
    app = FullEmotionDetector(root)
    root.mainloop()
