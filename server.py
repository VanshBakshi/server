from flask import Flask, request, jsonify

app = Flask(__name__)


def check_risk(bp, sugar, temp, hr):
    if bp > 140 or sugar > 200 or temp > 100 or hr > 120:
        return "High Risk"
    elif bp > 120 or sugar > 150 or temp > 99 or hr > 100:
        return "Medium Risk"
    else:
        return "Low Risk"

@app.route('/')
def home():
    return "Health Monitoring Server is Running!"


@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        bp = data.get("bp")
        sugar = data.get("sugar")
        temp = data.get("temp")
        hr = data.get("hr")

        risk = check_risk(bp, sugar, temp, hr)

        return jsonify({
            "bp": bp,
            "sugar": sugar,
            "temp": temp,
            "hr": hr,
            "risk_level": risk
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    app.run(port=6000, debug=True)