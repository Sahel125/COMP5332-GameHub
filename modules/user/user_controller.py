from flask import request, g
from modules.user import user_service
from helpers.utils import api_response
from helpers import jwt

def get_users():
    data = user_service.get_users()
    return api_response(data)

def create_user():
    body = request.get_json()
    data = user_service.create_user(body)
    return api_response(data)

def login():
    data = user_service.login(request.get_json())
    return api_response(data)

def get_user():
    user_id = g.user_id
    data = user_service.getUser(user_id)
    return api_response(data)