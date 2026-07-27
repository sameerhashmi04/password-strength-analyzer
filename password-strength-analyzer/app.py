from flask import Flask, render_template, request

app = Flask(__name__)

COMMON_PASSWORDS = [
    "password",
    "123456",
    "qwerty",
    "admin",
    "password123"
]

def analyze_password(password):
    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters")

    if any(c.islower() for c in password):
        score += 1
    else:
        suggestions.append("Add lowercase letters")

    if any(c.isupper() for c in password):
        score += 1
    else:
        suggestions.append("Add uppercase letters")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        suggestions.append("Add numbers")

    if any(not c.isalnum() for c in password):
        score += 1
    else:
        suggestions.append("Add special characters")

    if password.lower() in COMMON_PASSWORDS:
        suggestions.append("Avoid common passwords")
        score = max(score - 2, 0)

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, suggestions

@app.route("/", methods=["GET", "POST"])
def home():
    strength = None
    suggestions = []

    if request.method == "POST":
        password = request.form["password"]
        strength, suggestions = analyze_password(password)

    return render_template(
        "index.html",
        strength=strength,
        suggestions=suggestions
    )

if __name__ == "__main__":
    app.run(debug=True)