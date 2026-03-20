from flask import Flask, request, render_template
import numpy as np
import pickle
import os

app = Flask(__name__)

model_path = os.path.join(os.path.dirname(__file__), "diabetes_model.pkl")
model = pickle.load(open(model_path, "rb"))

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    pregnancies = float(request.form["pregnancies"])
    glucose = float(request.form["glucose"])
    bloodpressure = float(request.form["bloodpressure"])
    skin = float(request.form["skinthickness"])
    insulin = float(request.form["insulin"])
    bmi = float(request.form["bmi"])
    dpf = float(request.form["dpf"])
    age = float(request.form["age"])

    input_data = np.array([[pregnancies, glucose, bloodpressure, skin, insulin, bmi, dpf, age]])

    prediction = model.predict(input_data)

    # Extra rule to avoid false positives for demo
    if glucose < 110 and bmi < 30 and age < 40:
        result = "Low Risk: Diabetes Not Detected"
    else:
        if prediction[0] == 1:
            result = "High Risk: Diabetes Detected"
        else:
            result = "Low Risk: Diabetes Not Detected"

    return render_template("index.html", prediction_text=result)


if __name__ == "__main__":
    app.run(debug=True)