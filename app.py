from flask import Flask, request, jsonify, render_template
import joblib
import random   # added

app = Flask(__name__)

# Load your trained model
model = joblib.load("model.pkl")


def estimate_distance(signal):
    if signal >= -60:
        return 5.0
    elif signal >= -75:
        return 3.5
    elif signal >= -85:
        return 2.0
    elif signal >= -90:
        return 1.0
    else:
        return 0.2


# ✅ NEW: automatic signal based on lat & lon
def estimate_signal_from_location(lat, lon):
    # Simple simulation logic
    
    if 17 <= lat <= 18 and 78 <= lon <= 79:
        return random.randint(-70, -50)   # strong signal
    elif 15 <= lat <= 20:
        return random.randint(-85, -70)   # medium signal
    else:
        return random.randint(-100, -85)  # weak signal


# Serve frontend
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        lat = float(data["lat"])
        lon = float(data["lon"])

        # ❌ removed manual signal input
        # signal = float(data["signal_strength"])

        # ✅ auto signal
        signal = estimate_signal_from_location(lat, lon)

        speed = 30

        features = [[lat, lon, signal, speed]]

        prediction = model.predict(features)[0]
        distance = estimate_distance(signal)

        return jsonify({
            "latitude": lat,
            "longitude": lon,
            "signal_strength": signal,   # added for visibility
            "will_drop": int(prediction),
            "distance": float(distance)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(debug=True)

