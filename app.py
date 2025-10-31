from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

# Initial junction data
junctions = {
    "North": {"vehicles": 0, "type": "car", "time": 0},
    "East":  {"vehicles": 0, "type": "bike", "time": 0},
    "South": {"vehicles": 0, "type": "bus", "time": 0},
    "West":  {"vehicles": 0, "type": "truck", "time": 0}
}

weights = {"bike": 0.5, "car": 1.0, "bus": 1.5, "truck": 2.0}
current_green = None

def calculate_time(vehicles, vehicle_type):
    """Calculate green signal time based on vehicle type."""
    base_time = 8
    factor = weights.get(vehicle_type, 1)
    return int(base_time + vehicles * factor)

def update_traffic():
    """Simulate updated vehicle counts."""
    global current_green
    for road in junctions:
        junctions[road]["vehicles"] = random.randint(5, 25)
        junctions[road]["type"] = random.choice(list(weights.keys()))
        junctions[road]["time"] = calculate_time(junctions[road]["vehicles"], junctions[road]["type"])

    # Pick road with heaviest load
    current_green = max(
        junctions.keys(),
        key=lambda r: junctions[r]["vehicles"] * weights[junctions[r]["type"]]
    )

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/data")
def data():
    update_traffic()
    return jsonify({"junctions": junctions, "current_green": current_green})

if __name__ == "__main__":
    app.run(debug=True)
