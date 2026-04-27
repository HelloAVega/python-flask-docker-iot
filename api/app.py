from datetime import datetime, timezone
from flask import Flask, jsonify, request
from pymongo import MongoClient


app = Flask(__name__)
client = MongoClient("mongodb://mongodb:27017/")
db = client.iot_exam
collection = db.humidity


@app.route("/humidity", methods=["POST"])
def receive_humidity():
	data = request.get_json(silent=True) or {}
	humidity = data.get("humidity")

	if humidity is None:
		return jsonify({"status": "error", "message": "humidity is required"}), 400

	try:
		humidity = float(humidity)
	except (TypeError, ValueError):
		return jsonify({"status": "error", "message": "humidity must be a number"}), 400

	response_record = {
		"humidity": humidity,
		"timestamp": datetime.now(timezone.utc).isoformat(),
	}
	collection.insert_one(dict(response_record))
	return jsonify({"status": "ok", "message": "humidity stored", "data": response_record}), 201


@app.route("/humidity", methods=["GET"])
def get_humidity():
	data = list(collection.find({}, {"_id": 0}))
	return jsonify(data)


@app.route("/status", methods=["GET"])
def status():
	return jsonify({"status": "running", "service": "api", "database": "mongodb"})


if __name__ == "__main__":
	app.run(host="0.0.0.0", port=5000)