# Obsoleto: mantenha apenas para compatibilidade. Use backend.db.session.
from .db.session import Base, SessionLocal, get_db, engine  # noqa: F401
