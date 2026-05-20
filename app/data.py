import numpy as np
import csv
import os
from datetime import datetime
 
DATA_FILE = os.path.join(os.path.dirname(__file__), "attendance.csv")
COLUMNS = ["student_id", "name", "photo", "timestamp", "status"]
 
 
def save_attendance(student_id, name, photo_filename):
    """Save a new attendance record to CSV."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    row = [student_id, name, photo_filename, timestamp, "present"]
 
    file_exists = os.path.exists(DATA_FILE)
    with open(DATA_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(COLUMNS)
        writer.writerow(row)
 
 
def already_submitted(student_id):
    """Return True if this student already submitted attendance today."""
    if not os.path.exists(DATA_FILE):
        return False
 
    today = datetime.now().strftime("%Y-%m-%d")
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["student_id"] == student_id and row["timestamp"].startswith(today):
                return True
    return False
 
 
def get_all_attendance():
    """Read all attendance records and return as list of dicts."""
    if not os.path.exists(DATA_FILE):
        return []
 
    records = []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            records.append(row)
    return records
 
 
def generate_stats(records):
    """Use NumPy to compute attendance statistics."""
    if not records:
        return {
            "total": 0,
            "unique_students": 0,
            "present": 0,
            "attendance_rate": 0.0,
            "peak_hour": "N/A",
            "top_students": [],
        }
 
    statuses   = np.array([r["status"]     for r in records])
    names      = np.array([r["name"]       for r in records])
    ids        = np.array([r["student_id"] for r in records])
    timestamps = np.array([r["timestamp"]  for r in records])
 
    total          = len(statuses)
    present_count  = int(np.sum(statuses == "present"))
    unique_students = int(np.unique(ids).size)
    attendance_rate = round(float(present_count / total * 100), 1) if total > 0 else 0.0
 
    # Peak check-in hour using NumPy
    hours = np.array([int(ts[11:13]) for ts in timestamps])
    if len(hours) > 0:
        counts = np.bincount(hours, minlength=24)
        peak_hour_val = int(np.argmax(counts))
        peak_hour = f"{peak_hour_val:02d}:00 – {peak_hour_val:02d}:59"
    else:
        peak_hour = "N/A"
 
    # Top 5 most frequent students (by submission count)
    unique_ids, id_counts = np.unique(ids, return_counts=True)
    top_indices   = np.argsort(id_counts)[::-1][:5]
    top_students  = [
        {"student_id": unique_ids[i], "count": int(id_counts[i])}
        for i in top_indices
    ]
 
    return {
        "total": total,
        "unique_students": unique_students,
        "present": present_count,
        "attendance_rate": attendance_rate,
        "peak_hour": peak_hour,
        "top_students": top_students,
    }
 