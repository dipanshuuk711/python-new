from flask import Flask, render_template, request
import requests

BACKEND_URL = "http://0.0.0.0:8000/"

app = Flask(__name__) 
 
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():

    formdata = dict(request.form)
    response = requests.post(BACKEND_URL + 'submit', data=formdata)

    return response.text

if __name__ == '__main__':
    app.run(debug=True)
