"""Casos de uso para autenticación."""
from sqlalchemy.orm import Session
from app.infrastructure.database.models.user import UserModel
from app.core.security import verify_password


def authenticate_user(db: Session, username: str, password: str) -> UserModel | None:
    """Autentica un usuario verificando sus credenciales."""
    user = db.query(UserModel).filter(UserModel.username == username).first()
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user
