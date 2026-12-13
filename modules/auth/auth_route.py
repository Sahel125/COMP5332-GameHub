from flask import Blueprint
from modules.auth import auth_controller

auth_routes = Blueprint("auth", __name__, url_prefix="/auth")

@auth_routes.post("/login")
def login():
    return auth_controller.login()
