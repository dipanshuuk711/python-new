from flask import Flask, request, jsonify
from dotenv import load_dotenv
from pymongo import MongoClient
import os
load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")

client = MongoClient(MONGO_URI)

db = client.test

collection = db['flask-assignment']

app = Flask(__name__)

@app.route('/submit', methods=['POST'])
def submit():

    formdata = request.form.to_dict()
    print(formdata)
    collection.insert_one(formdata)
    return "Signup successful!!"

@app.route('/view', methods=['GET'])
def view():
    data = list(collection.find())
    data = list(data)
    for item in data:
        print(item)
        del item['_id']
    data = {
        'data': data
    }
    return jsonify(data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port= 8000, debug=True)
