from helpers import utils, jwt
from repository import user_repo, profile_repo

def get_users():
    try:
        users = user_repo.get_users()
        data = []
        for user in users:
            data.append(user.get_data())
        return {"status": True, "data" : data}
    except Exception as e:
        print(e)
        return {"status": False, "message" : str(e)}


def create_user(user):
    try:
        if user_repo.get_user_by_username(user["username"]):
            return {
                "status": False, "message" : "Username is already taken"
            }
        if user_repo.get_user_by_email(user["email"]):
            return {
                "status": False, "message" : "Email is already taken"
            }
        res = user_repo.create_user(
            username=user["username"],
            email=user["email"],
            password_hash=utils.hash_password(user["password"]),
            role=user.get("role", "user"),
            account_status=user.get("account_status", "active"),
            reviewer_verified=user.get("reviewer_verified"),
        )

        profile_repo.create_profile(res.user_id, bio="", avatar_url="")
        # not sure if this is the best design, having a separate table for profile, we could have used the user table to keep the bio and avatarurl... lmk tho maybe im missing something.

        return {
            "status": True, "data": res.get_data(), "statusCode": 201
        }
    
    except Exception as e:
        print(e)
        return {
            "status": False, "message": str(e)
        }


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



def getUser(user_id):
    try:
        user = user_repo.get_user_by_id(user_id)
        if not (user):
            return {
                "status": False,
                "message": "User not found"
            }

        profile = profile_repo.get_profile_by_user_id(user_id)

        data = user.get_data()
        data["profile"] = profile.get_data() if profile else None

        return {
            "status": True,
            "data": data
        }
    except Exception as e:
        print(e)
        return {
            "status": False,
            "message": str(e)
        }