from flask import Flask, request, jsonify

app = Flask(__name__)

appointments = []

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200

@app.route("/appointments", methods=["GET"])
def get_appointments():
    return jsonify(appointments), 200

@app.route("/appointments", methods=["POST"])
def create_appointment():
    data = request.get_json()

    # Double booking check
    for appt in appointments:
        if appt["doctor"] == data["doctor"] and appt["date"] == data["date"] and appt["time"] == data["time"]:
            return jsonify({"error": "Doctor already booked at this time"}), 400

    appointments.append(data)
    return jsonify(data), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
