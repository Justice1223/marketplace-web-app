
from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy(engine_options={"future": True})
