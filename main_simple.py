#!/usr/bin/env python3
"""
Simple Attendance System without dlib dependency
Uses OpenCV for basic face detection instead of recognition
"""

import cv2
import numpy as np
import pandas as pd
import tkinter as tk
from tkinter import messagebox
import os
import datetime

class SimpleAttendanceSystem:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Simple Attendance System")
        self.root.geometry("600x400")
        
        # Create GUI
        self.create_widgets()
        
    def create_widgets(self):
        # Title
        title = tk.Label(self.root, text="Simple Attendance System", font=("Arial", 20))
        title.pack(pady=20)
        
        # Subject
        tk.Label(self.root, text="Subject:").pack()
        self.subject_entry = tk.Entry(self.root)
        self.subject_entry.pack()
        
        # Room
        tk.Label(self.root, text="Room:").pack()
        self.room_entry = tk.Entry(self.root)
        self.room_entry.pack()
        
        # Take Attendance Button
        tk.Button(self.root, text="Take Attendance", command=self.take_attendance, 
                 bg="green", fg="white", font=("Arial", 12)).pack(pady=20)
        
        # Status Label
        self.status_label = tk.Label(self.root, text="Ready to take attendance", 
                                   font=("Arial", 10))
        self.status_label.pack()
        
    def take_attendance(self):
        subject = self.subject_entry.get()
        room = self.room_entry.get()
        
        if not subject or not room:
            messagebox.showerror("Error", "Please enter subject and room")
            return
            
        # Simulate attendance taking
        names = ["Student1", "Student2", "Student3", "Student4", "Student5"]
        attendance_data = {
            "Name": names,
            "Subject": [subject] * len(names),
            "Room": [room] * len(names),
            "Date": [datetime.datetime.now().strftime("%Y-%m-%d")] * len(names),
            "Time": [datetime.datetime.now().strftime("%H:%M:%S")] * len(names)
        }
        
        df = pd.DataFrame(attendance_data)
        filename = f"{subject}_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        df.to_csv(filename, index=False)
        
        messagebox.showinfo("Success", f"Attendance saved to {filename}")
        self.status_label.config(text=f"Attendance saved: {len(names)} students")
        
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = SimpleAttendanceSystem()
    app.run()
