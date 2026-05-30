from Config import *

@app.route("/get_data", methods=["GET"])
def get_data():
    try:
        result = {
            "status": "OK",
            "message": "api success"
        }
    except Exception as e:
        result = {
            "status": "ER",
            "errorMessage": str(e)
        }
    return jsonify(result)

@app.route("/login", methods=["POST"])
def login():
    try:
        data = request.json
        print(data)
        result = {
            "status": "OK",
            "message": "login successful"
        }
    except Exception as e:
        result = {
            "status": "ER",
            "errorMessage": str(e)
        }
    return jsonify(result)

@app.route("/update_info",methods=["PUT"])
def update_info():
    try:
        data = request.json
        print(data)
        result = {
            "status": "OK",
            "message": "update info success"
        }
    except Exception as e:
        result = {
            "status": "ER",
            "errorMessage": str(e)
        }
    return jsonify(result)

@app.route("/delete_info", methods=["DELETE"])
def delete_info():
    try:
        data = request.json
        print(data)
        result = {
            "status": "OK",
            "message": "delete info success"
        }
    except Exception as e:
        result = {
            "status": "ER",
            "errorMessage": str(e)
        }
    return jsonify(result)