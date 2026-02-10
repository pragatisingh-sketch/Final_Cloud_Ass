from flask import Flask, jsonify, render_template_string
import time
import os
from datetime import datetime, timezone

app = Flask(__name__)
start_time = time.time()

# Global list to store cpu history
cpu_history = [0.0] 

# ---------- SYSTEM UTILS ----------

def get_cpu_usage():
    """Calculates CPU usage. Always returns a dict to avoid subscript errors."""
    def read_stat():
        try:
            with open("/proc/stat", "r") as f:
                fields = list(map(int, f.readline().split()[1:]))
            return fields[3], sum(fields) # idle, total
        except Exception:
            return 0, 0

    idle1, total1 = read_stat()
    time.sleep(0.5)
    idle2, total2 = read_stat()

    idle_delta = idle2 - idle1
    total_delta = total2 - total1

    # Fix: Ensure we always assign a float to 'cpu' but return the dict
    if total_delta <= 0:
        cpu = 0.0
    else:
        cpu = max(0.0, round(100 * (1 - idle_delta / total_delta), 2))
    
    cpu_history.append(cpu)

    return {
        "current": cpu,
        "highest": max(cpu_history),
        "lowest": min(cpu_history)
    }

def get_memory():
    """Reads /proc/meminfo safely."""
    try:
        meminfo = {}
        with open("/proc/meminfo") as f:
            for line in f:
                parts = line.split(":")
                if len(parts) == 2:
                    meminfo[parts[0]] = int(parts[1].strip().split()[0])

        total = meminfo.get("MemTotal", 1) # Avoid div by zero
        available = meminfo.get("MemAvailable", meminfo.get("MemFree", total))
        used_percent = (total - available) / total * 100
        return round(used_percent, 2)
    except Exception:
        return 0.0

def calculate_health(cpu, mem):
    """Generates health score and UI colors."""
    score = 100 - ((cpu * 0.5) + (mem * 0.5))
    score = max(0, min(100, int(score)))

    if score > 70:
        return score, "Healthy System", "#16a34a"
    elif score >= 40:
        return score, "Warning: Moderate Load", "#facc15"
    return score, "Critical: High Load", "#dc2626"

# ---------- ROUTES ----------

@app.route("/analyze")
def analyze():
    """Returns JSON metrics for the dashboard."""
    cpu = get_cpu_usage()
    mem = get_memory()
    score, msg, color = calculate_health(cpu["current"], mem)

    data = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "uptime_seconds": int(time.time() - start_time),
        "cpu_metric": cpu,
        "memory_metric": f"{mem}%",
        "health_score": score,
        "status": msg
    }

    # Log the result
    try:
        with open("history.log", "a") as f:
            f.write(str(data) + "\n")
    except Exception:
        pass # Handle read-only filesystems if necessary

    return jsonify(data)

@app.route("/")
def home():
    # Initial load data
    cpu_data = get_cpu_usage()
    mem = get_memory()
    score, msg, color = calculate_health(cpu_data["current"], mem)

    logs = ""
    if os.path.exists("history.log"):
        try:
            with open("history.log") as f:
                logs = "".join(f.readlines()[-10:])
        except Exception:
            logs = "Could not read logs."

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Cloud Health Dashboard</title>
        <style>
            body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: {color}; color: white; padding: 40px; transition: background 0.5s; }}
            .container {{ max-width: 800px; margin: auto; }}
            .card {{ background: white; color: #333; padding: 25px; border-radius: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.2); margin-top: 20px; }}
            button {{ background: #2563eb; color: white; border: none; padding: 12px 24px; border-radius: 6px; cursor: pointer; font-size: 16px; font-weight: bold; }}
            button:hover {{ background: #1d4ed8; }}
            pre {{ background: #1e293b; color: #38bdf8; padding: 15px; border-radius: 8px; overflow-x: auto; font-size: 13px; }}
            .json-result {{ border-left: 5px solid #2563eb; background: #f8fafc; color: #1e293b; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Cloud Run Health Monitor</h1>
            <p>Current Status: <strong>{msg}</strong> | Score: <strong>{score}</strong></p>

            <div class="card">
                <button onclick="runAnalysis()">Run Live Analysis</button>
                
                <h3>Latest JSON Response</h3>
                <pre id="json-display" class="json-result">Waiting for input...</pre>

                <h3>Log History (Last 10)</h3>
                <pre>{logs if logs else "No history recorded yet."}</pre>
            </div>
        </div>

        <script>
            async function runAnalysis() {{
                const btn = document.querySelector('button');
                const display = document.getElementById('json-display');
                
                btn.innerText = "Processing...";
                btn.disabled = true;

                try {{
                    const response = await fetch('/analyze');
                    const data = await response.json();
                    display.innerText = JSON.stringify(data, null, 4);
                    // Optional: Update background color dynamically here if needed
                }} catch (e) {{
                    display.innerText = "Error fetching analysis.";
                }} finally {{
                    btn.innerText = "Run Live Analysis";
                    btn.disabled = false;
                }}
            }}
        </script>
    </body>
    </html>
    """
    return render_template_string(html)

if __name__ == "__main__":
    # Cloud Run uses the PORT environment variable
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)























































# from flask import Flask, jsonify, render_template_string
# import time
# import os
# from datetime import datetime

# app = Flask(__name__)
# start_time = time.time()

# # store cpu history
# cpu_history = []

# # ---------- CPU from /proc ----------
# def get_cpu_usage():
#     with open("/proc/stat", "r") as f:
#         line = f.readline()
#     values = line.split()[1:]
#     values = list(map(int, values))

#     idle = values[3]
#     total = sum(values)

#     time.sleep(0.5)

#     with open("/proc/stat", "r") as f:
#         line2 = f.readline()
#     values2 = list(map(int, line2.split()[1:]))

#     idle2 = values2[3]
#     total2 = sum(values2)

#     idle_delta = idle2 - idle
#     total_delta = total2 - total

#     cpu = 100 * (1 - idle_delta / total_delta)
#     cpu = round(cpu, 2)

#     cpu_history.append(cpu)

#     return {
#         "current": cpu,
#         "highest": max(cpu_history),
#         "lowest": min(cpu_history)
#     }

# # ---------- MEMORY from /proc ----------
# def get_memory():
#     meminfo = {}
#     with open("/proc/meminfo") as f:
#         for line in f:
#             key, value = line.split(":")
#             meminfo[key] = int(value.strip().split()[0])

#     total = meminfo["MemTotal"]
#     free = meminfo["MemAvailable"]

#     used_percent = (total - free) / total * 100
#     return round(used_percent, 2)

# # ---------- HEALTH SCORE ----------
# def health_score(cpu, mem):
#     score = 100 - ((cpu * 0.5) + (mem * 0.5))
#     score = max(0, min(100, int(score)))

#     if score > 60:
#         msg = "Healthy System"
#         color = "#16a34a"
#     elif score >= 40:
#         msg = "Partially Healthy"
#         color = "#facc15"
#     else:
#         msg = "Not Good / Low Security"
#         color = "#dc2626"

#     return score, msg, color

# # ---------- ANALYZE ROUTE ----------
# @app.route("/analyze")
# def analyze():
#     cpu = get_cpu_usage()
#     mem = get_memory()

#     score, msg, color = health_score(cpu["current"], mem)

#     uptime = int(time.time() - start_time)

#     data = {
#         "timestamp": datetime.utcnow().isoformat(),
#         "uptime_seconds": uptime,
#         "cpu_metric": cpu,
#         "memory_metric": mem,
#         "health_score": score,
#         "message": msg
#     }

#     # save log
#     with open("history.log", "a") as f:
#         f.write(str(data) + "\n")

#     return jsonify(data)

# # ---------- ROOT UI ----------
# @app.route("/")
# def home():
#     # read logs
#     logs = ""
#     if os.path.exists("history.log"):
#         with open("history.log") as f:
#             logs = f.read()

#     # get latest score for UI color
#     cpu = get_cpu_usage()
#     mem = get_memory()
#     score, msg, color = health_score(cpu["current"], mem)

#     html = f"""
#     <html>
#     <head>
#     <title>Cloud Health Dashboard</title>
#     <style>
#         body {{
#             font-family: Arial;
#             background:{color};
#             color:white;
#             padding:40px;
#         }}
#         .card {{
#             background:white;
#             color:black;
#             padding:20px;
#             border-radius:10px;
#         }}
#         button {{
#             padding:10px;
#             margin:10px;
#             font-size:16px;
#         }}
#         pre {{
#             background:black;
#             color:lime;
#             padding:10px;
#             height:200px;
#             overflow:auto;
#         }}
#     </style>
#     </head>

#     <body>
#         <h1>Cloud Run Health Dashboard</h1>
#         <h2>Score: {score}</h2>
#         <h3>{msg}</h3>

#         <div class="card">
#             <button onclick="fetch('/analyze').then(r=>r.json()).then(d=>alert(JSON.stringify(d,null,2)))">
#                 Run Analyze
#             </button>

#             <h3>Log History</h3>
#             <pre>{logs}</pre>
#         </div>
#     </body>
#     </html>
#     """

#     return render_template_string(html)

# # ---------- RUN ----------
# if __name__ == "__main__":
#     app.run(host="0.0.0.0", port=8080)
