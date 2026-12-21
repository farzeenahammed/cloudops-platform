from flask import Flask, jsonify
from datetime import datetime
import socket
import psutil
import time

app = Flask(__name__)


@app.get("/")
def home():
    return jsonify({
        "project": "CloudOps Platform",
        "message": "Welcome to Cloud Operations Portal",
        "hostname": socket.gethostname(),
        "status": "running",
        "timestamp": datetime.now().isoformat()
    })


@app.get("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "CloudOps Platform"
    })


@app.get("/system")
def system():
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/")

    return jsonify({
        "cpu_usage_percent": psutil.cpu_percent(interval=1),
        "memory": {
            "total_gb": round(memory.total / (1024 ** 3), 2),
            "used_percent": memory.percent
        },
        "disk": {
            "total_gb": round(disk.total / (1024 ** 3), 2),
            "used_percent": disk.percent
        }
    })

@app.get("/system/uptime")
def system_uptime():
    boot_time = psutil.boot_time()
    uptime_seconds = int(time.time() - boot_time)

    return jsonify({
        "uptime_seconds": uptime_seconds,
        "uptime_hours": round(uptime_seconds / 3600, 2),
        "status": "running"
    })


@app.get("/network")
def network():

    hostname = "google.com"
    start_time = time.time()

    try:
        ip_address = socket.gethostbyname(hostname)

        dns_time = round((time.time() - start_time) * 1000, 2)

        connection = socket.create_connection(
            (hostname, 443), timeout=5
        )
        connection.close()

        return jsonify({
            "hostname": hostname,
            "ip_address": ip_address,
            "dns_resolution": "successful",
            "internet_connectivity": "available",
            "dns_response_time_ms": dns_time
        })

    except socket.gaierror:
        return jsonify({
            "hostname": hostname,
            "dns_resolution": "failed",
            "internet_connectivity": "unknown"
        }), 503

    except OSError as error:
        return jsonify({
            "hostname": hostname,
            "dns_resolution": "successful",
            "internet_connectivity": "unavailable",
            "error": str(error)
        }), 503



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
