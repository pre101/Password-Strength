from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)


def check_password_strength(password: str) -> dict:
    score = 0
    feedback = []

    # Basic Rules

    length = len(password)

    if length >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters.")

    if length >= 12:
        score += 1

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add at least one number.")

    if re.search(r"[!@#$%^&*()_\-+=\[\]{};:'\",.<>?/\\|`~]", password):
        score += 1
    else:
        feedback.append("Add at least one special character.")

    # Penalties for weak patterns

    common_passwords = {
        "password", "123456", "12345678", "qwerty", "abc123",
        "password123", "admin", "letmein", "welcome", "iloveyou"
    }

    if password.lower() in common_passwords:
        score = max(score - 3, 0)
        feedback.append("This password is too common.")

    if re.search(r"(.)\1\1", password):
        score = max(score - 1, 0)
        feedback.append("Avoid repeating the same character multiple times.")

    if re.search(r"(1234|abcd|qwerty)", password.lower()):
        score = max(score - 1, 0)
        feedback.append("Avoid easy sequences like '1234' or 'abcd'.")

    # Strength level

    if score <= 2:
        strength = "WEAK"
        color = "#e74c3c"
        width = "25%"
    elif score <= 4:
        strength = "MODERATE"
        color = "#f39c12"
        width = "50%"
    elif score <= 5:
        strength = "STRONG"
        color = "#3498db"
        width = "75%"
    else:
        strength = "VERY STRONG"
        color = "#2ecc71"
        width = "100%"

    return {
        "score": score,
        "strength": strength,
        "color": color,
        "width": width,
        "feedback": feedback if feedback else ["Great Password."]
    }


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/check", methods=["POST"])
def check():
    data = request.get_json()
    password = data.get("password", "")
    result = check_password_strength(password)
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)
