from flask import Flask, render_template, request
from models import register_user
from models import login

app = Flask(__name__)


@app.route("/")
def hello_world():
    return app.response_class(status=403)


@app.route("/signup", methods=["POST"])
def signup():
    try:
        body = request.json
        
        username = body["username"]
        password = body["password"]
        register_user(username, password)        
    except Exception as e:
        return app.response_class(status=400, response=str(e))
    return app.response_class(status=201)


@app.route("/login", methods=["POST"])
def login():
    try:
        body = request.json
        username = body["username"]
        password = body["password"]
        user = login(username, password)
    except Exception as e:
        return app.response_class(status=403, response=str(e))
    return app.response_class(status=201, headers={"Set-Cookies": user.username})