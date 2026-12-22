# === Stage 68: Тесты импорта и экспорта ===
# Project: ClimbLog
import csv
import json
import io


def export_json(record):
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=record.keys())
    writer.writeheader()
    writer.writerow(record)
    return buffer.getvalue()


def import_json(text):
    return json.loads(text)


def export_csv(record):
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=record.keys())
    writer.writeheader()
    writer.writerow(record)
    return buffer.getvalue()


def import_csv(text):
    reader = csv.DictReader(io.StringIO(text))
    return next(reader)


def read_json_file(path):
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def write_json_file(path, record):
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(record, handle, ensure_ascii=False, indent=2)


def read_csv_file(path):
    with open(path, "r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader)


def write_csv_file(path, record):
    with open(path, "w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=record.keys())
        writer.writeheader()
        writer.writerow(record)
