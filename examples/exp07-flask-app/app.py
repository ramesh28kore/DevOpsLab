"""TechFest registration app - Exercise 7 (containerized with Docker)."""
import os
import re

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
registrations = []          # in-memory store; enough for a lab demo

EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
PHONE_RE = re.compile(r"^[6-9]\d{9}$")
EVENTS = ["Hackathon", "Paper Presentation", "Code Debugging", "Technical Quiz"]


def validate(data):
    """Return a list of error messages for one registration."""
    errors = []
    if len(data.get("name", "").strip()) < 3:
        errors.append("Name must have at least 3 letters.")
    if not EMAIL_RE.match(data.get("email", "").strip()):
        errors.append("Enter a valid email address.")
    if not PHONE_RE.match(data.get("phone", "").strip()):
        errors.append("Enter a valid 10-digit mobile number.")
    if data.get("event") not in EVENTS:
        errors.append("Please choose an event.")
    return errors


@app.route("/")
def home():
    return render_template("index.html", events=EVENTS,
                           version=os.environ.get("APP_VERSION", "1.0"))


@app.route("/health")
def health():
    return jsonify(status="UP")


@app.route("/register", methods=["POST"])
def register():
    data = request.get_json(silent=True) or request.form.to_dict()
    errors = validate(data)
    if errors:
        return jsonify(ok=False, errors=errors), 400
    entry = {k: data[k].strip() for k in ("name", "email", "phone", "event")}
    registrations.append(entry)
    return jsonify(ok=True, message=f"Thank you, {entry['name']}! You are registered for {entry['event']}.",
                   count=len(registrations)), 201


@app.route("/registrations")
def list_registrations():
    return jsonify(registrations)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
