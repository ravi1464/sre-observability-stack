from flask import Flask, jsonify
from prometheus_flask_exporter import PrometheusMetrics
import random
import time

app = Flask(__name__)
metrics = PrometheusMetrics(app)

@app.route('/')
def home():
    return jsonify({"status": "running", "service": "sre-demo"})

@app.route('/health')
def health():
    return jsonify({"status": "healthy"}), 200

@app.route('/api/orders')
def orders():
    time.sleep(random.uniform(0.1, 0.5))
    return jsonify({"orders": 42}), 200

@app.route('/api/payments')
def payments():
    if random.random() < 0.15:
        return jsonify({"error": "Payment failed"}), 500
    return jsonify({"status": "payment processed"}), 200

@app.route('/slow')
def slow():
    time.sleep(3)
    return jsonify({"status": "slow response"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
