from flask import Flask, render_template, jsonify, request
import random
app = Flask(__name__)
state = {"profit": 0, "running": False, "target": 100, "max_loss": 50, "broker": "Not Connected", "info": "Connect broker first"}
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/connect", methods=["POST"])
def connect():
    data = request.json
    state["broker"] = data.get("broker","") + " - " + data.get("login","")
    state["info"] = f"Connected to {state['broker']} (DEMO MODE)"
    return jsonify(state)
@app.route("/start/<int:target>/<int:loss>")
def start(target, loss):
    state["target"] = target
    state["max_loss"] = loss
    state["profit"] = 0
    state["running"] = True
    state["info"] = "AI dey trade..."
    return jsonify(state)
@app.route("/trade")
def trade():
    if not state["running"]:
        return jsonify(state)
    state["profit"] += random.uniform(-10, 15)
    state["profit"] = round(state["profit"], 2)
    if state["profit"] >= state["target"]:
        state["info"] = f'TARGET REACHED! ${state["profit"]}'
        state["running"] = False
    elif state["profit"] <= -state["max_loss"]:
        state["info"] = f'STOP LOSS! ${state["profit"]}'
        state["running"] = False
    return jsonify(state)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
