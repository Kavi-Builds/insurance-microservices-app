from flask import Flask, request, jsonify

app = Flask(__name__)

def calculate_risk(age, vehicle, location):
    risk_score = 0

    # Age risk
    if age < 25:
        risk_score += 40
    elif age < 40:
        risk_score += 25
    else:
        risk_score += 15

    # Vehicle risk
    if vehicle.lower() == "sports":
        risk_score += 30
    elif vehicle.lower() == "car":
        risk_score += 20
    else:
        risk_score += 10

    # Location risk
    if location.lower() in ["toronto", "new york", "los angeles"]:
        risk_score += 25
    else:
        risk_score += 10

    if risk_score >= 70:
        level = "HIGH"
    elif risk_score >= 40:
        level = "MEDIUM"
    else:
        level = "LOW"

    return risk_score, level


@app.route("/calculate-risk", methods=["POST"])
def risk():
    data = request.json

    age = data.get("age")
    vehicle = data.get("vehicle")
    location = data.get("location")

    score, level = calculate_risk(age, vehicle, location)

    return jsonify({
        "risk_score": score,
        "risk_level": level
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)