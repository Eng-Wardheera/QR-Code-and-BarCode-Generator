
from flask import Flask, render_template
from flask import send_from_directory, make_response


app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")




@app.route("/sw.js")
def service_worker():
    response = make_response(
        send_from_directory(
            app.root_path,
            "sw.js",
            mimetype="application/javascript"
        )
    )

    response.headers["Service-Worker-Allowed"] = "/"
    response.headers["Cache-Control"] = "no-cache"

    return response


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
