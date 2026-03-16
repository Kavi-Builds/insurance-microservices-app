from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/send-notification", methods=["POST"])
def send_notification():
    data = request.json

    policy_id = data.get("policy_id")
    customer_name = data.get("customer_name")
    policy_status = data.get("policy_status")

    # Simulate sending notification
    print(f"Notification: Policy {policy_id} for {customer_name} is {policy_status}.")

    return jsonify({
        "message": f"Notification sent for policy {policy_id}",
        "status": "SUCCESS"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003)

    