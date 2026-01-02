from flask import Flask
import requests
from flask import jsonify
app= Flask(__name__)

@app.route("/data")
def func():
    response= requests.get("https://api.stackexchange.com/2.3/questions?order=desc&sort=activity&site=stackoverflow")
    data = response.json()
    return jsonify(data)


if __name__ == "__main__":
    app.run(debug =True)

    