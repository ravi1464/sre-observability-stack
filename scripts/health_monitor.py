"""
SRE Health Monitor
Continuously checks service endpoints and tracks SLO compliance.
"""
import requests
import time
from datetime import datetime

ENDPOINTS = {
    "home":     "http://localhost:5000/",
    "health":   "http://localhost:5000/health",
    "orders":   "http://localhost:5000/api/orders",
    "payments": "http://localhost:5000/api/payments"
}

SLO_TARGETS = {
    "error_rate": 0.001,
    "latency_ms": 500
}

results = []

def check_endpoint(name, url):
    try:
        start = time.time()
        response = requests.get(url, timeout=5)
        latency_ms = (time.time() - start) * 1000
        success = response.status_code == 200
        results.append(success)
        if len(results) > 100:
            results.pop(0)
        error_rate = 1 - (sum(results) / len(results))
        slo_icon = "SLO OK" if error_rate <= SLO_TARGETS["error_rate"] else "SLO BREACH"
        lat_icon = "OK" if latency_ms <= SLO_TARGETS["latency_ms"] else "SLOW"
        status = "UP" if success else "DOWN"
        print(f"[{datetime.now().strftime('%H:%M:%S')}] {name:<12} | {status} | "
              f"{latency_ms:>6.0f}ms {lat_icon} | ErrorRate: {error_rate:.1%} | {slo_icon}")
    except Exception as e:
        print(f"[{datetime.now().strftime('%H:%M:%S')}] {name:<12} | DOWN | {e}")

def monitor():
    print("=" * 65)
    print("SRE Health Monitor Started")
    print(f"SLO: {(1-SLO_TARGETS['error_rate']):.1%} availability | {SLO_TARGETS['latency_ms']}ms latency")
    print("=" * 65)
    while True:
        for name, url in ENDPOINTS.items():
            check_endpoint(name, url)
        print("-" * 65)
        time.sleep(10)

if __name__ == "__main__":
    monitor()
