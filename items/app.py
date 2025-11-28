from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/items')
def get_items():
    return jsonify(service='items', items=['apple', 'banana', 'cherry'])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
