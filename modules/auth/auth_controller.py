from flask import request
from helpers.utils import api_response
from modules.auth import auth_service


def login():
    data = auth_service.login(request.get_json())
    return api_response(data)