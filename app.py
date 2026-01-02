
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/<int:num>")

def armstrong(num):
   
    # Convert number to string to easily iterate digits
    digits = str(num)
    power = len(digits)

    # Calculate the sum of digits each raised to the power
    total = sum(int(d)**power for d in digits)

    # Check Armstrong condition
    if total == num:
         result = {
        "number": num,
        "is_armstrong": True,
        "IP_Address": "1.21.123.111"
        }
          
    else:
         result = {
        "number": num,
        "is_armstrong": False,
        "IP_Address": "1.21.123.111"
        }
         
    return jsonify(result)                
 
    
if __name__== "__main__":    
   app.run(debug =True)
    