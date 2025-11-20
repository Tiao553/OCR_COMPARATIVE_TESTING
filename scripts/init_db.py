"""
Script simples para inicializar as tabelas no banco configurado em DATABASE_URL.

Uso:
  python scripts/init_db.py
"""
from backend.db.session import Base, engine


def init():
    Base.metadata.create_all(bind=engine)
    print("Tabelas criadas com sucesso.")


if __name__ == "__main__":
    init()
