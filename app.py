from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api', methods=['GET'])
def get_names():
    names_list = []
    
    try:
        with open('names.txt', 'r', encoding='utf-8') as file:
            for line in file:
                clean_name = line.strip()
                if clean_name:  
                    names_list.append({"name": clean_name})
                    
        return jsonify(names_list), 200

    except FileNotFoundError:
        return jsonify({"error": "File not found"}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port= 8000, debug=True)

