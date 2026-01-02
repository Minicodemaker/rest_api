from flask import Flask
import requests
from flask import jsonify
app= Flask(__name__)

@app.route("/data")

def func():
    titles=[]
    account=[]
    response = requests.get("https://api.stackexchange.com/2.3/questions?order=desc&sort=activity&site=stackoverflow")
    alldata =response.json()
    for data in response.json()['items']:
        titles.append(data['title'])
        account.append(data['owner']['account_id'])
    return jsonify({"all":alldata},{"titles":titles},{"account":account})

if __name__ == "__main__":
    app.run( debug= True) 