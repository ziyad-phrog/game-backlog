from flask import Flask, render_template, request
import requests
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")
@app.route("/search",methods=["POST","GET"])
def search_page():
    if request.method=="POST":
        dasearch=request.form.get("game_name")
        api_url=f"https://api.rawg.io/api/games?key=99fc8a185e8f401da5bca2ab456f423f&search={dasearch}"
        response=requests.get(api_url)
        data=response.json()
        return render_template("search.html", games=data["results"])

    return render_template("search.html")
@app.route("/gamelist")
def gamelist():
    if request.method="POST":
        
    return render_template("gamelist.html")
if __name__ == "__main__":
    app.run(debug=True)
