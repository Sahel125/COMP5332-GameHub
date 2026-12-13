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

@user_routes.get("/me/profile")
@auth_middleware.auth
def get_profile():
    return user_controller.get_user()


@user_routes.get("/<int:user_id>/profile")
@auth_middleware.auth
def get_user_profile(user_id):
    return user_controller.get_user()