import os
from dotenv import load_dotenv

load_dotenv()

sqlite_config = {
    "dbFile" : os.getenv("SQLITE_PATH", "gamehub.db")
}

jwt_config = {
    "jwt_secret" : os.environ["JWT_SECRET"]
}

cloudinary_config = {

}
