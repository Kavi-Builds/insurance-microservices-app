from flask import Flask, request, jsonify
import requests
import uuid

app = Flask(__name__)

RISK_SERVICE_URL = "http://risk-service-svc:5001/calculate-risk"
NOTIFICATION_SERVICE_URL = "http://notification-service-svc:5003/send-notification"


@app.route("/create-policy", methods=["POST"])
def create_policy():
    # Step 1: Read input data
    data = request.json
    customer_name: str = data.get("customer_name", "")
    age: int = data.get("age", 0)
    vehicle: str = data.get("vehicle", "")
    location: str = data.get("location", "")

    # Step 2: Call Risk Service
    risk_score: int = 0
    risk_level: str = "UNKNOWN"
    status: str = "PENDING"
    policy_id: str = str(uuid.uuid4())

    try:
        risk_response = requests.post(
            RISK_SERVICE_URL,
            json={
                "age": age,
                "vehicle": vehicle,
                "location": location
            },
            timeout=5
        )
        risk_data = risk_response.json()
        risk_score = risk_data.get("risk_score", 0)
        risk_level = risk_data.get("risk_level", "UNKNOWN")

        # Step 3: Policy decision logic
        if risk_level == "HIGH":
            status = "REJECTED"
        else:
            status = "APPROVED"

    except Exception as e:
        print("Error calling Risk Service:", e)
        status = "ERROR"

    # Step 4: Call Notification Service
    try:
        notification_response = requests.post(
            NOTIFICATION_SERVICE_URL,
            json={
                "policy_id": policy_id,
                "customer_name": customer_name,
                "policy_status": status
            },
            timeout=5
        )
        print("Notification Service response:", notification_response.text)
    except Exception as e:
        print("Failed to send notification:", e)

    # Step 5: Return policy result
    return jsonify({
        "policy_id": policy_id,
        "customer_name": customer_name,
        "risk_score": risk_score,
        "risk_level": risk_level,
        "policy_status": status
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)