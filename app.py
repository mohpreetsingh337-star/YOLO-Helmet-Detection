import os

from flask import Flask, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename

from utils.detector import detect_image

from config import (
    UPLOAD_FOLDER,
    RESULT_FOLDER,
    ALLOWED_EXTENSIONS,
    MAX_CONTENT_LENGTH
)


app = Flask(__name__)


app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["RESULT_FOLDER"] = RESULT_FOLDER
app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH


os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)



def allowed_file(filename):

    return (
        "." in filename and
        filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )



@app.route("/")
def index():

    return render_template("index.html")



@app.route("/predict", methods=["POST"])
def predict():

    if "image" not in request.files:

        return redirect(url_for("index"))


    file = request.files["image"]


    if file.filename == "":

        return redirect(url_for("index"))



    if not allowed_file(file.filename):

        return "Unsupported file format."



    filename = secure_filename(file.filename)



    upload_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        filename
    )


    file.save(upload_path)



    result_filename, prediction_data = detect_image(
        upload_path,
        app.config["RESULT_FOLDER"]
    )



    return render_template(
        "index.html",
        uploaded_image="uploads/" + filename,
        result_image="results/" + result_filename,
        prediction=prediction_data
    )



if __name__ == "__main__":

    app.run(
        debug=True,
        host="0.0.0.0",
        port=5001
    )