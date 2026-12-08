
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/api')
def home():
    return jsonify({
        "message": "Backend is running successfully!",
        "project": "Kubernetes Deployment on Amazon EKS",
        "status": "Healthy"
    })

@app.route('/health')
def health():
    return jsonify({"status": "healthy"}), 200

@app.route('/ready')
def ready():
    return jsonify({"status": "ready"}), 200

@app.route('/api/load')
def load():
    result = sum(i * i for i in range(500000))
    return jsonify({"result": result})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

