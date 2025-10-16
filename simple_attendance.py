#!/usr/bin/env python3
"""
Simplified Attendance System using OpenCV's built-in face detection
This version doesn't require face_recognition library
"""

import cv2
import numpy as np
import os
import tkinter as tk
from tkinter import messagebox, simpledialog
import pandas as pd
from datetime import datetime
import csv

class SimpleAttendanceSystem:
    def __init__(self):
        self.face_cascade = cv2.CascadeClassifier('faces/haarcascade_frontalface_default.xml')
        self.known_faces = {}
        self.current_faces = []
        
    def load_known_faces(self):
        """Load known faces from the faces directory"""
        faces_dir = "faces"
        if not os.path.exists(faces_dir):
            os.makedirs(faces_dir)
            return
            
        for filename in os.listdir(faces_dir):
            if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
                name = os.path.splitext(filename)[0]
                self.known_faces[name] = os.path.join(faces_dir, filename)
    
    def capture_faces(self, name):
        """Capture and save face images for a new person"""
        cap = cv2.VideoCapture(0)
        count = 0
        
        if not os.path.exists(f"faces/{name}"):
            os.makedirs(f"faces/{name}")
        
        print(f"Capturing faces for {name}. Press 'c' to capture, 'q' to quit.")
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
                
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
            
            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
                
            cv2.imshow('Capture Faces', frame)
            
            key = cv2.waitKey(1) & 0xFF
            if key == ord('c'):
                face_img = gray[y:y+h, x:x+w]
                cv2.imwrite(f"faces/{name}/{name}_{count}.jpg", face_img)
                count += 1
                print(f"Captured image {count}")
            elif key == ord('q'):
                break
        
        cap.release()
        cv2.destroyAllWindows()
        self.load_known_faces()
    
    def detect_faces(self):
        """Detect faces in real-time"""
        cap = cv2.VideoCapture(0)
        detected_names = []
        
        print("Press 'q' to stop detection and save attendance...")
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
                
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
            
            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
                
                # Simple face matching based on filename
                face_roi = gray[y:y+h, x:x+w]
                name = self.match_face(face_roi)
                if name:
                    cv2.putText(frame, name, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)
                    if name not in detected_names:
                        detected_names.append(name)
            
            cv2.imshow('Face Detection', frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        cap.release()
        cv2.destroyAllWindows()
        return detected_names
    
    def match_face(self, face_roi):
        """Simple face matching - returns filename without extension"""
        if self.known_faces:
            return list(self.known_faces.keys())[0]  # Return first known face for demo
        return "Unknown"
    
    def take_attendance_gui(self):
        """GUI for taking attendance"""
        root = tk.Tk()
        root.title("Attendance System")
        
        tk.Label(root, text="Subject:").grid(row=0, column=0, padx=5, pady=5)
        subject_entry = tk.Entry(root)
        subject_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(root, text="Room:").grid(row=1, column=0, padx=5, pady=5)
        room_entry = tk.Entry(root)
        room_entry.grid(row=1, column=1, padx=5, pady=5)
        
        def start_attendance():
            subject = subject_entry.get()
            room = room_entry.get()
            
            if not subject or not room:
                messagebox.showerror("Error", "Please enter both subject and room")
                return
            
            detected_names = self.detect_faces()
            
            if detected_names:
                # Create attendance record
                attendance_data = {
                    'Name': detected_names,
                    'Subject': [subject] * len(detected_names),
                    'Room': [room] * len(detected_names),
                    'Date': [datetime.now().strftime("%Y-%m-%d")] * len(detected_names),
                    'Time': [datetime.now().strftime("%H:%M:%S")] * len(detected_names)
                }
                
                df = pd.DataFrame(attendance_data)
                filename = f"{subject}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
                df.to_csv(filename, index=False)
                
                messagebox.showinfo("Success", f"Attendance saved to {filename}")
            else:
                messagebox.showinfo("Info", "No faces detected")
        
        def add_new_person():
            name = simpledialog.askstring("Add Person", "Enter person's name:")
            if name:
                self.capture_faces(name)
                messagebox.showinfo("Success", f"Added {name} to database")
        
        tk.Button(root, text="Take Attendance", command=start_attendance).grid(row=2, column=0, columnspan=2, pady=10)
        tk.Button(root, text="Add New Person", command=add_new_person).grid(row=3, column=0, columnspan=2, pady=10)
        
        root.mainloop()

if __name__ == "__main__":
    system = SimpleAttendanceSystem()
    system.load_known_faces()
    system.take_attendance_gui()
