from flask import Flask
import socket
import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return f"""
    <h1>LAB 8 - CI/CD Pipeline with Jenkins and Docker</h1>
    <h2>Flask App is running in Docker container</h2>
    <p>Student: Luu Van Thiet</p>
    <p>Hostname: {socket.gethostname()}</p>
    <p>Time: {datetime.datetime.now()}</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
