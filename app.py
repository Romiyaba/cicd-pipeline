from flask import Flask, jsonify, request

app = Flask(__name__)


def add(a: int, b: int) -> int:
    return a + b


@app.route("/")
def home():
    return jsonify(message="Hello from the CI/CD practice app!", version="1.0.0")


@app.route("/health")
def health():
    return jsonify(status="ok")


@app.route("/add")
def add_route():
    try:
        a = int(request.args.get("a", 0))
        b = int(request.args.get("b", 0))
    except ValueError:
        return jsonify(error="a and b must be integers"), 400
    return jsonify(result=add(a, b))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
