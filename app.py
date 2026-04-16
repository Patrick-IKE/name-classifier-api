from flask import Flask, jsonify, request
import requests
from datetime import datetime, timezone

app = Flask(__name__)
app.json.sort_keys = False

@app.route("/api/classify", methods=["GET"])
def classify_name():
    name = request.args.get("name")
    print("Incoming name: ", name)

    if name is None or name.strip() == "":
        return jsonify({"status": "error",
                        "message": "Missing or empty name parameter"}), 400

    if not name.isalpha():
        return jsonify({"status": "error",
                        "message": "Name is not a string"}), 422

    try:
        response = requests.get("https://api.genderize.io", params={"name": name})

        if response.status_code != 200:
            return jsonify({"status": "error",
                            "message": "Upstream API error"}), 502
        data = response.json()

        gender = data.get("gender")
        probability = data.get("probability")
        count = data.get("count")

        if probability is not None:
            probability = float(probability)

        if count is not None:
            count = int(count)

        if gender is None or count == 0:
            return jsonify({"status": "error",
                            "message": "No prediction available for the provided name"}), 422

        sample_size = count


        return jsonify({"status": "success",
                        "data":{"name": name.lower(),
                                 "gender": gender,
                                 "probability": float(probability),
                                 "sample_size": int(sample_size),
                                 "is_confident": probability >= 0.7 and count >= 100,
                                 "processed_at": datetime.now(timezone.utc).isoformat()}}), 200

    except Exception:
        return jsonify({"status": "error",
                        "message": "Server failure"}), 500

@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    return response

if __name__ == "__main__":
    app.run(debug=True)