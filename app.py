import ssl
from flask import Flask


app = Flask(__name__)

STUDENT_NAME = "Anton Plakhotia"
STUDENT_GROUP = "KP-31"


@app.route("/hello")
def hello():
    return f"Hello from {STUDENT_NAME} {STUDENT_GROUP}"


if __name__ == '__main__':
    context = ssl.SSLContext(ssl.PROTOCOL_TLSv1_2)
    context.load_cert_chain("cert.pem", "key.pem")

    app.run("localhost", 5000, ssl_context=context)
