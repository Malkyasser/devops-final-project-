from flask import Flask, render_template, request, redirect, url_for, flash, session
import os
from data import save_attendance, get_all_attendance, generate_stats, already_submitted
from datetime import datetime
 
app = Flask(__name__)
app.secret_key = "attendance_secret_key"
 
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), "static", "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
 
DOCTOR_CODE = "DOC2024"
DOCTOR_PASSWORD = "doctor123"
 
 
# ─── Student Check-in ────────────────────────────────────────────────────────
 
@app.route("/", methods=["GET", "POST"])
def student():
    if request.method == "POST":
        student_id = request.form.get("student_id", "").strip()
        name = request.form.get("name", "").strip()
        code = request.form.get("code", "").strip()
        photo = request.files.get("photo")
 
        if not student_id or not name or not code:
            flash("Please fill in all fields.", "error")
            return redirect(url_for("student"))
 
        if code != DOCTOR_CODE:
            flash("Wrong code! Ask your doctor for the correct code.", "error")
            return redirect(url_for("student"))
 
        if not photo or photo.filename == "":
            flash("Photo is required.", "error")
            return redirect(url_for("student"))
 
        # Prevent duplicate submissions for the same student today
        if already_submitted(student_id):
            flash(f"Attendance already recorded for ID {student_id} today.", "error")
            return redirect(url_for("student"))
 
        # Save photo
        ext = os.path.splitext(photo.filename)[1] or ".jpg"
        photo_filename = f"{student_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}{ext}"
        photo.save(os.path.join(UPLOAD_FOLDER, photo_filename))
 
        save_attendance(student_id, name, photo_filename)
        flash(f"Attendance recorded! Welcome, {name} ✅", "success")
        return redirect(url_for("student"))
 
    return render_template("student.html")
 
 
# ─── Doctor Login / Logout ───────────────────────────────────────────────────
 
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        password = request.form.get("password", "").strip()
        if password == DOCTOR_PASSWORD:
            session["doctor"] = True
            return redirect(url_for("dashboard"))
        flash("Wrong password.", "error")
    return render_template("login.html")
 
 
@app.route("/logout")
def logout():
    session.pop("doctor", None)
    return redirect(url_for("login"))
 
 
# ─── Dashboard (protected) ───────────────────────────────────────────────────
 
@app.route("/dashboard")
def dashboard():
    if not session.get("doctor"):
        flash("Please log in to view the dashboard.", "error")
        return redirect(url_for("login"))
 
    records = get_all_attendance()
    stats = generate_stats(records)
    return render_template("dashboard.html", records=records, stats=stats)
 
 
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)