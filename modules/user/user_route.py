from flask import Blueprint
from modules.user import user_controller
from middlewares import auth_middleware

user_routes = Blueprint("user", __name__, url_prefix="/users")

@user_routes.get("")
def get_users():
    return user_controller.get_users()


@user_routes.post("")
def create_user():
    return user_controller.create_user()


@user_routes.post("/login")
def login():
    return user_controller.login()

@user_routes.get("/me/profile")
@auth_middleware.auth
def get_me_profile():
    return user_controller.get_user()