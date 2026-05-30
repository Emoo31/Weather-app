from flask import Flask, render_template, request, jsonify, send_from_directory
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    error = None

    if request.method == "POST":
        city = request.form["city"]
        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric",
            "lang": "en"
        }
        response = requests.get(BASE_URL, params=params)

        if response.status_code == 200:
            data = response.json()
            weather = {
                "city": data["name"],
                "temp": data["main"]["temp"],
                "condition": data["weather"][0]["description"],
                "humidity": data["main"]["humidity"],
                "feels_like": data["main"]["feels_like"]
            }
        else:
            error = "City not found, please try again!"

    return render_template("index.html", weather=weather, error=error)

@app.route('/googleb6f1a8c95d5b1f4b.html')
def google_verify():
    return send_from_directory('.', 'googleb6f1a8c95d5b1f4b.html')

@app.route("/city-suggest")
def city_suggest():
    query = request.args.get("q", "")
    if len(query) < 2:
        return jsonify([])

    params = {
        "q": query,
        "limit": 5,
        "appid": API_KEY
    }
    response = requests.get("https://api.openweathermap.org/geo/1.0/direct", params=params)

    if response.status_code == 200:
        results = response.json()
        suggestions = []
        for s in results:
            country = s.get("country", "")
            state = s.get("state", "")
            label = f"{s['name']}{', ' + state if state else ''}, {country}"
            suggestions.append({"name": s["name"], "label": label})
        return jsonify(suggestions)

    return jsonify([])


if __name__ == "__main__":
    app.run(debug=True)
