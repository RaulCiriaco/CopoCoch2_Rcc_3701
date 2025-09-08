from flask import Flask, send_file, request
from koch import generate_half_snowflake
import os

app = Flask(__name__)

@app.route("/")
def home():
    return send_file("static/index.html")

@app.route("/koch")
def koch():
    depth = int(request.args.get("depth", 3))
    path = generate_half_snowflake(depth=depth)
    return send_file(path, mimetype='image/png')

if __name__ == "__main__":
    os.makedirs("static/images", exist_ok=True)
    app.run(debug=True)
