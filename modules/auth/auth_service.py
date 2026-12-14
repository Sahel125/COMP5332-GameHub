from helpers import utils, jwt
from repository import user_repo



def login(payload):
    try:
        email = payload['email']
        password = payload['password']

        user = user_repo.get_user_by_email(email)
        if (not user):
            return {
                "status" : False,
                "message" : "Could not find user with this email"
            }

        check = utils.verify_password(password, user.password_hash)

        if not (check):
            return {
                "status" : False,
                "message" : "Incorrect Password"
            }

        jwtToken = jwt.create_access_token(user.user_id, user.username)

        data = user.get_data()
        data["jwtToken"] = jwtToken

        return {
            "status" : True,
            "data" : data,
            "message" : "Login Successful"
        }
    except Exception as e:
        print(e)
        return {
            "status": False,
            "message": str(e)
        }

