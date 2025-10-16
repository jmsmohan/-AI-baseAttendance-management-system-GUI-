#!/usr/bin/env python3
"""
Basic Attendance System - Manual entry version
This version works without complex dependencies
"""

import tkinter as tk
from tkinter import messagebox, simpledialog
import pandas as pd
from datetime import datetime
import os
import csv

class BasicAttendanceSystem:
    def __init__(self):
        self.students = []
        self.attendance_records = []
        self.load_students()
    
    def load_students(self):
        """Load student names from faces directory"""
        faces_dir = "faces"
        if os.path.exists(faces_dir):
            for filename in os.listdir(faces_dir):
                if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
                    name = os.path.splitext(filename)[0]
                    if name not in self.students:
                        self.students.append(name)
    
    def add_student(self, name):
        """Add a new student"""
        if name and name not in self.students:
            self.students.append(name)
            return True
        return False
    
    def take_attendance(self, subject, room, present_students):
        """Record attendance for given students"""
        attendance_data = []
        
        for student in self.students:
            status = "Present" if student in present_students else "Absent"
            attendance_data.append({
                'Name': student,
                'Subject': subject,
                'Room': room,
                'Date': datetime.now().strftime("%Y-%m-%d"),
                'Time': datetime.now().strftime("%H:%M:%S"),
                'Status': status
            })
        
        # Save to CSV
        filename = f"{subject}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        df = pd.DataFrame(attendance_data)
        df.to_csv(filename, index=False)
        
        return filename
    
    def create_gui(self):
        """Create the main GUI"""
        root = tk.Tk()
        root.title("Basic Attendance System")
        root.geometry("500x400")
        
        # Student management frame
        student_frame = tk.LabelFrame(root, text="Student Management", padx=5, pady=5)
        student_frame.pack(padx=10, pady=10, fill="x")
        
        student_listbox = tk.Listbox(student_frame, height=5)
        student_listbox.pack(pady=5, fill="x")
        
        def refresh_students():
            student_listbox.delete(0, tk.END)
            for student in sorted(self.students):
                student_listbox.insert(tk.END, student)
        
        def add_student_dialog():
            name = simpledialog.askstring("Add Student", "Enter student name:")
            if name and self.add_student(name):
                refresh_students()
                messagebox.showinfo("Success", f"Added {name}")
            elif name:
                messagebox.showwarning("Warning", "Student already exists")
        
        tk.Button(student_frame, text="Add Student", command=add_student_dialog).pack(pady=5)
        
        # Attendance frame
        attendance_frame = tk.LabelFrame(root, text="Take Attendance", padx=5, pady=5)
        attendance_frame.pack(padx=10, pady=10, fill="x")
        
        tk.Label(attendance_frame, text="Subject:").grid(row=0, column=0, sticky="w")
        subject_entry = tk.Entry(attendance_frame)
        subject_entry.grid(row=0, column=1, sticky="ew", padx=5)
        
        tk.Label(attendance_frame, text="Room:").grid(row=1, column=0, sticky="w")
        room_entry = tk.Entry(attendance_frame)
        room_entry.grid(row=1, column=1, sticky="ew", padx=5)
        
        # Present students selection
        tk.Label(attendance_frame, text="Present Students:").grid(row=2, column=0, sticky="nw")
        
        present_frame = tk.Frame(attendance_frame)
        present_frame.grid(row=2, column=1, sticky="ew", padx=5)
        
        present_vars = {}
        for i, student in enumerate(self.students):
            var = tk.BooleanVar()
            chk = tk.Checkbutton(present_frame, text=student, variable=var)
            chk.grid(row=i//3, column=i%3, sticky="w")
            present_vars[student] = var
        
        def take_attendance():
            subject = subject_entry.get()
            room = room_entry.get()
            
            if not subject or not room:
                messagebox.showerror("Error", "Please enter subject and room")
                return
            
            present_students = [student for student, var in present_vars.items() if var.get()]
            
            filename = self.take_attendance(subject, room, present_students)
            messagebox.showinfo("Success", f"Attendance saved to {filename}")
        
        tk.Button(attendance_frame, text="Take Attendance", command=take_attendance).grid(row=3, column=0, columnspan=2, pady=10)
        
        refresh_students()
        
        root.mainloop()

if __name__ == "__main__":
    system = BasicAttendanceSystem()
    system.create_gui()
