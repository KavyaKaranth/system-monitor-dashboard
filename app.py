from flask import Flask, render_template, jsonify
import psutil
import time

app = Flask(__name__)

def get_system_metrics():
    cpu_percent = psutil.cpu_percent(interval=0.5)
    virtual_mem = psutil.virtual_memory()
    disk = psutil.disk_usage('/')

    return {
        "cpu_percent": cpu_percent,
        "memory_total_mb": round(virtual_mem.total / (1024**2), 1),
        "memory_used_mb": round(virtual_mem.used / (1024**2), 1),
        "memory_percent": virtual_mem.percent,
        "disk_total_gb": round(disk.total / (1024**3), 1),
        "disk_used_gb": round(disk.used / (1024**3), 1),
        "disk_percent": disk.percent,
        "timestamp": int(time.time())
    }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/metrics')
def metrics():
    return jsonify(get_system_metrics())

if __name__ == '__main__':
    # Use 0.0.0.0 for access from other machines on local network (optional)
    app.run(host='127.0.0.1', port=5000, debug=True)
