# 🎓 Student Attendance System

A simple Python/Flask web app for marking student attendance using a doctor-provided code and a photo.

---

## 📁 Project Structure

```
attendance-system/
├── app/
│   ├── app.py              # Flask routes (Person 1)
│   ├── data.py             # NumPy data logic (Person 3)
│   ├── attendance.csv      # Auto-created when first student submits
│   ├── static/uploads/     # Student photos saved here
│   └── templates/
│       ├── student.html    # Student check-in page (Person 2)
│       └── dashboard.html  # Doctor dashboard (Person 2)
├── Dockerfile              # (Person 4)
├── docker-compose.yml      # (Person 4)
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run

### Option 1 — With Docker (recommended)
```bash
docker compose up --build
```
Then open: http://localhost:5000

### Option 2 — Without Docker
```bash
pip install -r requirements.txt
cd app
python app.py
```
Then open: http://localhost:5000

---

## 🔑 Default Doctor Code
The code is set in `app.py`:
```python
DOCTOR_CODE = "DOC2024"
```
Change it to whatever you want.

---

## 👥 Team Git Workflow

### Step 1 — Person 4 sets up the repo
1. Create a new repo on GitHub called `attendance-system`
2. Push this code:
```bash
git init
git add .
git commit -m "initial project setup"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/attendance-system.git
git push -u origin main
```

### Step 2 — Everyone clones it
```bash
git clone https://github.com/YOUR_USERNAME/attendance-system.git
```

### Step 3 — Each person works on their own branch
```bash
# Person 1
git checkout -b feature/backend

# Person 2
git checkout -b feature/frontend

# Person 3
git checkout -b feature/data

# Person 4
git checkout -b feature/docker
```

### Step 4 — Push your work
```bash
git add .
git commit -m "describe what you did"
git push origin feature/your-branch-name
```

### Step 5 — Merge on GitHub
- Go to the GitHub repo
- Open a Pull Request for each branch → merge into `main`

---

## 📱 Pages
| URL | Description |
|---|---|
| `http://localhost:5000/` | Student check-in page |
| `http://localhost:5000/dashboard` | Doctor's attendance dashboard |
