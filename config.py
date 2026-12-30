import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

MODEL_PATH = os.path.join(BASE_DIR, "models", "best.pt")

UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")

RESULT_FOLDER = os.path.join(BASE_DIR, "static", "results")

ALLOWED_EXTENSIONS = {
    "jpg",
    "jpeg",
    "png",
    "bmp",
    "webp"
}

MAX_CONTENT_LENGTH = 16 * 1024 * 1024