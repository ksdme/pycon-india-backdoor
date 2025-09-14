import gevent
from flask import Flask
from gevent.pywsgi import WSGIServer
from gevent.backdoor import BackdoorServer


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
    server = BackdoorServer(
        ("127.0.0.1", 5001),
        banner="Hello from the Flask App Backdoor!",
        locals={"global_state": global_state},
    )
    gevent.spawn(server.serve_forever)

    print("Serving backdoor on 127.0.0.1:5001")
    print("Serving app on http://0.0.0.0:5000")

    http_server = WSGIServer(("0.0.0.0", 5000), app)
    http_server.serve_forever()
