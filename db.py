from sqlalchemy.orm import sessionmaker
from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import declarative_base

# La base para declarar tus modelos
Base = declarative_base()

# La URL de la base de datos, el archivo se crea solo.
SQLALCHEMY_DATABASE_URL = "sqlite:///./database.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={
    "check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Define tu modelo de datos (la tabla)


class Personaje(Base):
    __tablename__ = "personajes"
    id = Column(Integer, primary_key=True)
    nombre = Column(String)
    nivel = Column(Integer)
    habilidades = Column(String, default="")



if __name__ == "__main__":
    # --- La línea clave que te faltaba ---
    # Esta línea crea todas las tablas en la base de datos
    # si no existen, usando el 'engine' que definiste.
    Base.metadata.create_all(bind=engine)
    # ---
    print("La base de datos y sus tablas se han creado correctamente.")
