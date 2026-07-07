"""
app.py
-----------------------------
Main Flask application for
College Placement Prediction.
"""

from pathlib import Path

from flask import Flask, render_template, request

from predict import predict_placement

from config import (
    SECRET_KEY,
    DEBUG,
    HOST,
    PORT
)

BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BASE_DIR.parent

# =====================================================
# Create Flask App
# =====================================================

app = Flask(
    __name__,
    template_folder=str(PROJECT_ROOT / "frontend" / "templates"),
    static_folder=str(PROJECT_ROOT / "frontend" / "static")
)

app.config["SECRET_KEY"] = SECRET_KEY


# =====================================================
# Home Page
# =====================================================

@app.route("/")
def home():
    return render_template("home.html")


# =====================================================
# Prediction Page
# =====================================================


@app.route("/prediction")
def prediction():
    return render_template("prediction.html")

@app.route("/predict", methods=["POST"])
def predict():

    # Get form values
    cgpa = float(request.form["cgpa"])
    internship = request.form["internship"]
    projects = int(request.form["projects"])
    aptitude = float(request.form["aptitude"])
    communication = float(request.form["communication"])
    ssc = float(request.form["ssc"])
    hsc = float(request.form["hsc"])

    prediction = predict_placement(
        cgpa,
        internship,
        projects,
        aptitude,
        communication,
        ssc,
        hsc
    )

    return render_template(
        "prediction.html",
        prediction=prediction
    )

@app.route("/analysis")
def analysis():
    return render_template("analysis.html")

@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(
        debug=False,
        use_reloader=False,
        host=HOST,
        port=PORT
    )