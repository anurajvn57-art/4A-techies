import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATASET_DIR = os.path.join(BASE_DIR, "dataset")

DATASET_PATH = os.path.join(
    DATASET_DIR,
    "CollegePlacement.csv"
)

SECRET_KEY = "college-placement-secret-key"

DEBUG = True

HOST = "127.0.0.1"

PORT = 5000