from flask import Flask, render_template, jsonify, request
import json

app = Flask(__name__)

FILE = "requests.json"

def load_requests():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_request(req):
    data = load_requests()
    data.append(req)
    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)

@app.route("/api/requests", methods=["POST"])
def receive_request():
    data = request.json
    save_request(data)
    return jsonify({"status": "success"}), 200

@app.route("/api/requests", methods=["GET"])
def get_requests():
    return jsonify(load_requests())
@app.route("/api/requests/<int:index>", methods=["DELETE"])
def delete_request(index):
    data = load_requests()
    if 0 <= index < len(data):
        deleted = data.pop(index)
        with open(FILE, "w") as f:
            json.dump(data, f, indent=2)
        return jsonify({"status": "deleted", "deleted": deleted}), 200
    else:
        return jsonify({"error": "Invalid index"}), 400

@app.route("/receiver")
def receiver():
    return render_template("receiver.html")

@app.route("/")
def index():
    return render_template("website.html")

if __name__ == "__main__":
    app.run(debug=True)
