from flask import Flask, render_template, request, session, redirect, url_for
import json
from datetime import datetime

app = Flask(__name__)
app.secret_key = "secret123"

def check_symptoms(symptom):
    symptom = symptom.lower()

    if "fever" in symptom and "cough" in symptom:
        return {
            "disease": "Flu or Viral Infection",
            "precautions": [
                "Take rest",
                "Drink plenty of fluids",
                "Take paracetamol if needed",
                "Consult doctor if fever persists"
            ]
        }

    elif "headache" in symptom and "nausea" in symptom:
        return {
            "disease": "Migraine",
            "precautions": [
                "Rest in a quiet dark room",
                "Avoid screen exposure",
                "Stay hydrated",
                "Consult doctor if severe"
            ]
        }

    elif "chest pain" in symptom:
        return {
            "disease": "Possible Heart Issue",
            "precautions": [
                "Seek immediate medical help",
                "Avoid physical activity",
                "Do not ignore symptoms"
            ]
        }

    elif "stomach pain" in symptom and "diarrhea" in symptom:
        return {
            "disease": "Food Poisoning",
            "precautions": [
                "Drink ORS",
                "Avoid outside food",
                "Stay hydrated",
                "Consult doctor if severe"
            ]
        }

    elif "sore throat" in symptom:
        return {
            "disease": "Throat Infection",
            "precautions": [
                "Drink warm water",
                "Avoid cold drinks",
                "Gargle with salt water"
            ]
        }

    elif "fatigue" in symptom and "weight loss" in symptom:
        return {
            "disease": "Possible Diabetes or Thyroid Issue",
            "precautions": [
                "Check blood sugar levels",
                "Maintain healthy diet",
                "Consult doctor for tests"
            ]
        }

    else:
        return {
            "disease": "Unknown Condition",
            "precautions": [
                "Monitor symptoms",
                "Consult a doctor for proper diagnosis"
            ]
        }
   
@app.route("/", methods=["GET", "POST"]) 
def home(): 
    if "user" not in session: 
     return redirect(url_for("login"))
    data = {"disease": "", "precautions": []}

    if request.method == "POST":
        symptom = request.form["symptom"]
        data = check_symptoms(symptom)

        # Save to history
        new_entry = {
    "user": session["user"],
    "symptom": symptom,
    "disease": data["disease"],
    "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

        try:
            with open("history.json", "r") as file:
                history = json.load(file)
        except:
            history = []

        history.append(new_entry)

        with open("history.json", "w") as file:
            json.dump(history, file, indent=4)

    return render_template(
        "index.html",
        disease=data["disease"],
        precautions=data["precautions"]
    )
@app.route("/history")
def history():
    if "user" not in session:
        return redirect(url_for("login"))
    try:
        with open("history.json", "r") as file:
            history = json.load(file)
    except:
        history = []
    history = [h for h in history if h.get("user") == session["user"]]

    return render_template("history.html", history=history)
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        try:
            with open("users.json", "r") as file:
                users = json.load(file)
        except:
            users = []

        users.append({"username": username, "password": password})

        with open("users.json", "w") as file:
            json.dump(users, file, indent=4)

        return redirect(url_for("login"))

    return render_template("register.html")
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        try:
            with open("users.json", "r") as file:
                users = json.load(file)
        except:
            users = []

        for user in users:
            if user["username"] == username and user["password"] == password:
                session["user"] = username
                return redirect(url_for("home"))

        return "Invalid Credentials"

    return render_template("login.html")
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)