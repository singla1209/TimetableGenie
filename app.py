from flask import Flask, request, render_template, jsonify
from logic import secret_formula

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/calc", methods=["POST"])
def calc():
    data = request.json
    x = int(data["x"])
    y = int(data["y"])
    result = secret_formula(x, y)
    return jsonify({"result": result})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
