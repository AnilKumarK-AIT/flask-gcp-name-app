from flask import Flask, render_template, request
from google.cloud import storage

app = Flask(__name__)

BUCKET_NAME = "anil-name-app-bucket"

def save_name(name):
    client = storage.Client()
    bucket = client.bucket(BUCKET_NAME)
    blob = bucket.blob("names.txt")

    old = ""
    if blob.exists():
        old = blob.download_as_text()

    blob.upload_from_string(old + name + "\n")

@app.route("/", methods=["GET", "POST"])
def index():
    message = None
    if request.method == "POST":
        name = request.form["name"]
        save_name(name)
        message = "Name stored in Cloud Storage!"
    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
