from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify(service='users', message='Hello from users service')

@app.route('/health')
def health():
    return 'ok', 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
