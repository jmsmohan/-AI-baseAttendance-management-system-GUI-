import tkinter as tk
from tkinter import messagebox
import cv2
import face_recognition
import os
import numpy as np
from PIL import Image, ImageTk
import datetime

# Function to load known faces
def load_known_faces(path="faces"):
    known_face_encodings = []
    known_face_names = []

    if not os.path.exists(path):
        os.makedirs(path)

    for file in os.listdir(path):
        img_path = os.path.join(path, file)
        img = face_recognition.load_image_file(img_path)
        encodings = face_recognition.face_encodings(img)

        if len(encodings) > 0:
            known_face_encodings.append(encodings[0])
            known_face_names.append(os.path.splitext(file)[0])

    return known_face_encodings, known_face_names

# Function to mark attendance
def mark_attendance(name):
    with open("attendance.csv", "a") as f:
        now = datetime.datetime.now()
        f.write(f"{name},{now.strftime('%Y-%m-%d %H:%M:%S')}\n")

# Function to classify face and run webcam
def classify_face():
    known_face_encodings, known_face_names = load_known_faces()

    # ✅ FIX: force Windows to use DirectShow backend
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    cap.set(cv2.CAP_PROP_FPS, 60)

    if not cap.isOpened():
        messagebox.showerror("Error", "❌ Camera not accessible")
        return

    while True:
        ret, img = cap.read()
        if not ret:
            break

        rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        face_locations = face_recognition.face_locations(rgb_img)
        face_encodings = face_recognition.face_encodings(rgb_img, face_locations)

        for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
            matches = face_recognition.compare_faces(known_face_encodings, face_encoding)
            name = "Unknown"

            face_distances = face_recognition.face_distance(known_face_encodings, face_encoding)
            best_match_index = np.argmin(face_distances)

            if matches[best_match_index]:
                name = known_face_names[best_match_index]
                mark_attendance(name)

            cv2.rectangle(img, (left, top), (right, bottom), (0, 255, 0), 2)
            cv2.putText(img, name, (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

        cv2.imshow("Video", img)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()

# GUI setup
root = tk.Tk()
root.title("AI Attendance System")
root.geometry("400x300")

label = tk.Label(root, text="Face Recognition Attendance System", font=("Arial", 14))
label.pack(pady=20)

btn_start = tk.Button(root, text="Start Attendance", font=("Arial", 12), command=classify_face)
btn_start.pack(pady=10)

btn_exit = tk.Button(root, text="Exit", font=("Arial", 12), command=root.quit)
btn_exit.pack(pady=10)

root.mainloop()
