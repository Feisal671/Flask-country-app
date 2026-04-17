from flask import Flask, render_template, request, session
import requests
from urllib.parse import quote

app = Flask(__name__)
app.secret_key = "123456"

@app.route("/", methods=["GET", "POST"])
def index():
    country_data = None
    error = None
    if "favourites" not in session:
        session["favourites"] = []

    if request.method == "POST":
        if "add_favourite" in request.form:
            country_name = request.form.get("country_name")
            if country_name and country_name not in session["favourites"]:
                session["favourites"].append(country_name)
                session.modified = True
                
        elif "country" in request.form:
            country_name = request.form.get("country")
            url = f"https://restcountries.com/v3.1/name/{quote(country_name)}"
            headers = {"User-Agent": "Mozilla/5.0"}
            response = requests.get(url, headers=headers)

            if response.status_code == 200:
                data = response.json()
                if data:
                    country = data[0]
                    country_data = {
                        "name": country["name"]["common"],
                        "capital": country.get("capital", ["N/A"])[0] if country.get("capital") else "N/A",
                        "population": country["population"],
                        "region": country["region"],
                        "flag": country["flags"]["png"]
                    }
                else:
                    error = "Country not found. Please try again."
            else:
                error = "Error fetching data. Please try again."

    return render_template("index.html", country_data=country_data, error=error, favourites=session["favourites"])

if __name__ == "__main__":
    app.run(debug=True)