from flask import Flask
from gevent.pywsgi import WSGIServer


app = Flask(__name__)


global_state = {
    "greeting_template": "Hello {}",
}


@app.route("/")
def root():
    return {
        "message": global_state["greeting_template"].format("PyCon") 
    }


if __name__ == "__main__":
    print("Serving on http://0.0.0.0:5000")
    http_server = WSGIServer(("0.0.0.0", 5000), app)
    http_server.serve_forever()
