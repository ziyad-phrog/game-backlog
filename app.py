from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")
@app.route("/search",methods=["POST","GET"])
def search_page():
    if request.method=="POST":
        dasearch=request.form.get("game_name")
        print(dasearch)
        return render_template("search.html")
    return render_template("search.html")
if __name__ == "__main__":
    app.run(debug=True)
