import csv
import os

FILE_NAME = "data.csv"

def init_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["date", "type", "category", "amount"])

def add_record(record):
    with open(FILE_NAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(record)

def read_records():
    with open(FILE_NAME, "r") as f:
        reader = csv.DictReader(f)
        return list(reader)