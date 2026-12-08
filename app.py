from flask import Flask
import os

app = Flask(__name__)

count = 0

@app.route("/")
def index():
    global count
    count += 1
    return f"visits: {count}\n"

@app.route("/health")
def health():
    return "ok\n"

if __name__=="__main__":
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", "5000")))
           
