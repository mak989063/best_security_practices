from flask import Flask, request
import subprocess

app = Flask(__name__)

# ADD THIS ROOT ROUTE
@app.route('/')
def home():
    return "Flask application is running", 200

# Existing ping endpoint
@app.route('/ping', methods=['GET'])
def ping():
    cmd = request.args.get('cmd')

    if cmd:
        result = subprocess.check_output(
            cmd,
            shell=True,
            text=True
        )
        return result

    return "No command provided"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
