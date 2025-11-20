import os
import logging
from vector_distance import compute_distance
from flask import Flask, request, jsonify

#logging
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/requests.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Server Started")


app = Flask(__name__)

#Create a route for POST method
@app.route("/distance", methods = ["POST"])
def distance():
    data = request.get_json(silent=True)

    if not data:
        logging.warning("Invalid JSON payload")
        return jsonify({"error" : "Invalid json payload"}), 400
    
    a = data.get("a")
    b = data.get("b")

    logging.info(f"Incoming request | a ={a}, b = {b}")

    if (a is None or not isinstance(a, list) or len(a) == 0) or (b is None or not isinstance(b, list) or len(b) == 0):
        logging.warning(f"Rejected: Missing or empty lists | a = {a}, b = {b}")
        return jsonify({"error" : "invalid or missing data"}), 400
       
    if len(a) != len(b):
        logging.warning(f"Rejected: Missmatch length | len(a) = {len(a)}, b = {len(b)}")
        return jsonify({"error": "List should have equal no. of data"}), 400
    
    if (not all(isinstance(v,(int,float)) for v in a)) or (not all(isinstance(v,(int,float)) for v in b)):
        logging.warning(f"Rejected : Non-numeric values | a = {a},b = {b}")
        return jsonify({"error" : "Data must be list of numbers"}), 400
    

    try:
        result = compute_distance(a,b)
        logging.info(f"Computation executed successfully | result = {result}")
    except Exception as e:
        logging.warning(f"Computation failed | error = {e}")
        return jsonify({"error" : str(e)}), 400
    
    return jsonify({"result" : result})


if __name__ == "__main__":
    app.run(debug=True)
    

    

    
    
    

    





