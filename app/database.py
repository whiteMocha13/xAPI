from sqlalchemy import create_engine
from app.config import settings

engine = create_engine(settings.database_url)  #Created a SQLAlchemy engine to create a connection to the Database.
