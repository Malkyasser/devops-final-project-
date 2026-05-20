import pytest
import os
import csv
import tempfile
import sys

# Make sure we can import from the app folder
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))

import data


# ─── Helpers ─────────────────────────────────────────────────────────────────

@pytest.fixture(autouse=True)
def temp_data_file(tmp_path, monkeypatch):
    """Redirect DATA_FILE to a temp file for every test so they don't interfere."""
    temp_csv = str(tmp_path / "attendance.csv")
    monkeypatch.setattr(data, "DATA_FILE", temp_csv)
    yield temp_csv


# ─── save_attendance ─────────────────────────────────────────────────────────

def test_save_attendance_creates_file(temp_data_file):
    data.save_attendance("S001", "Ali Hassan", "s001_photo.jpg")
    assert os.path.exists(temp_data_file)


def test_save_attendance_writes_correct_data(temp_data_file):
    data.save_attendance("S001", "Ali Hassan", "s001_photo.jpg")
    records = data.get_all_attendance()
    assert len(records) == 1
    assert records[0]["student_id"] == "S001"
    assert records[0]["name"] == "Ali Hassan"
    assert records[0]["status"] == "present"


def test_save_attendance_multiple_students(temp_data_file):
    data.save_attendance("S001", "Ali Hassan", "s001.jpg")
    data.save_attendance("S002", "Sara Ahmed", "s002.jpg")
    data.save_attendance("S003", "Mohamed Tarek", "s003.jpg")
    records = data.get_all_attendance()
    assert len(records) == 3


def test_save_attendance_writes_header_once(temp_data_file):
    data.save_attendance("S001", "Ali Hassan", "s001.jpg")
    data.save_attendance("S002", "Sara Ahmed", "s002.jpg")
    with open(temp_data_file, "r") as f:
        lines = f.readlines()
    # First line is header, then 2 data rows = 3 lines total
    assert len(lines) == 3


# ─── get_all_attendance ───────────────────────────────────────────────────────

def test_get_all_attendance_empty_when_no_file(temp_data_file):
    records = data.get_all_attendance()
    assert records == []


def test_get_all_attendance_returns_all_records(temp_data_file):
    data.save_attendance("S001", "Ali Hassan", "s001.jpg")
    data.save_attendance("S002", "Sara Ahmed", "s002.jpg")
    records = data.get_all_attendance()
    assert len(records) == 2


# ─── already_submitted ───────────────────────────────────────────────────────

def test_already_submitted_false_when_no_file(temp_data_file):
    assert data.already_submitted("S001") is False


def test_already_submitted_true_after_submission(temp_data_file):
    data.save_attendance("S001", "Ali Hassan", "s001.jpg")
    assert data.already_submitted("S001") is True


def test_already_submitted_false_for_different_student(temp_data_file):
    data.save_attendance("S001", "Ali Hassan", "s001.jpg")
    assert data.already_submitted("S002") is False


def test_already_submitted_does_not_block_different_students(temp_data_file):
    data.save_attendance("S001", "Ali Hassan", "s001.jpg")
    data.save_attendance("S002", "Sara Ahmed", "s002.jpg")
    assert data.already_submitted("S001") is True
    assert data.already_submitted("S002") is True
    assert data.already_submitted("S003") is False


# ─── generate_stats ──────────────────────────────────────────────────────────

def test_generate_stats_empty_records():
    stats = data.generate_stats([])
    assert stats["total"] == 0
    assert stats["unique_students"] == 0
    assert stats["attendance_rate"] == 0.0


def test_generate_stats_total_count(temp_data_file):
    data.save_attendance("S001", "Ali Hassan", "s001.jpg")
    data.save_attendance("S002", "Sara Ahmed", "s002.jpg")
    records = data.get_all_attendance()
    stats = data.generate_stats(records)
    assert stats["total"] == 2


def test_generate_stats_all_present(temp_data_file):
    data.save_attendance("S001", "Ali Hassan", "s001.jpg")
    data.save_attendance("S002", "Sara Ahmed", "s002.jpg")
    records = data.get_all_attendance()
    stats = data.generate_stats(records)
    assert stats["present"] == 2
    assert stats["attendance_rate"] == 100.0


def test_generate_stats_unique_students(temp_data_file):
    data.save_attendance("S001", "Ali Hassan", "s001.jpg")
    data.save_attendance("S002", "Sara Ahmed", "s002.jpg")
    data.save_attendance("S001", "Ali Hassan", "s001_2.jpg")  # duplicate ID
    records = data.get_all_attendance()
    stats = data.generate_stats(records)
    assert stats["unique_students"] == 2  # S001 and S002 only


def test_generate_stats_peak_hour_not_na(temp_data_file):
    data.save_attendance("S001", "Ali Hassan", "s001.jpg")
    records = data.get_all_attendance()
    stats = data.generate_stats(records)
    assert stats["peak_hour"] != "N/A"


def test_generate_stats_top_students_returned(temp_data_file):
    data.save_attendance("S001", "Ali Hassan", "s001.jpg")
    data.save_attendance("S002", "Sara Ahmed", "s002.jpg")
    records = data.get_all_attendance()
    stats = data.generate_stats(records)
    assert isinstance(stats["top_students"], list)
    assert len(stats["top_students"]) > 0
