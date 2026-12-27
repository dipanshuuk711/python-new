from flask import Flask, render_template, request
from datetime import datetime
from dotenv import load_dotenv
from pymongo import MongoClient
import os
load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")

client = MongoClient(MONGO_URI)

db = client.test

collection = db['flask-assignment']

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():

    formdata = request.form.to_dict()
    print(formdata)
    collection.insert_one(formdata)
    return "Signup successful!!"

if __name__ == '__main__':
    app.run(debug=True)
