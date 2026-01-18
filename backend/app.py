from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd

app = Flask(__name__)
CORS(app)  # ✅ FIX: allow frontend to talk to backend

@app.route('/upload', methods=['POST'])
def upload_log():
    try:
        file = request.files['file']

        # Load file
        if file.filename.endswith('.csv'):
            df = pd.read_csv(file)
        elif file.filename.endswith('.json'):
            df = pd.read_json(file)
        else:
            return jsonify({"error": "Unsupported file format"}), 400

        # ✅ Ensure required columns exist
        required_cols = ['ResponseTime', 'CPU', 'Memory', 'ErrorCode', 'Server']
        for col in required_cols:
            if col not in df.columns:
                return jsonify({"error": f"Missing column: {col}"}), 400

        # Metrics
        avg_latency = round(df['ResponseTime'].mean(), 2)
        error_rate = round((df[df['ErrorCode'] != 200].shape[0] / len(df)) * 100, 2)
        peak_cpu = int(df['CPU'].max())
        peak_memory = int(df['Memory'].max())
        requests_per_server = df['Server'].value_counts().to_dict()

        # Alerts
        alerts = []
        if avg_latency > 1000:
            alerts.append("⚠️ High Latency Detected")
        if error_rate > 5:
            alerts.append("⚠️ Error Spike Detected")
        if peak_cpu > 80:
            alerts.append("⚠️ High CPU Usage")

        return jsonify({
            "avg_latency": avg_latency,
            "error_rate": error_rate,
            "peak_cpu": peak_cpu,
            "peak_memory": peak_memory,
            "requests_per_server": requests_per_server,
            "alerts": alerts
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True)
