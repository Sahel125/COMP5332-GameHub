from database import db
from sqlalchemy import select
from models.profile_model import Profile


def get_profile_by_user_id(user_id: int) -> Profile | None:
    return db.session.execute(
        select(Profile).where(Profile.user_id == user_id)
    ).scalar_one_or_none()


def create_profile(
    user_id: int,
    bio: str | None = None,
    avatar_url: str | None = None,
    visibility: str = "public",
) -> Profile:
    profile = Profile(
        user_id=user_id,
        bio=bio,
        avatar_url=avatar_url,
        visibility=visibility,
    )
    db.session.add(profile)
    db.session.commit()
    db.session.refresh(profile)
    return profile
