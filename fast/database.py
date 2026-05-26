from sqlalchemy import create_engine
from sqlalchemy.orm  import sessionmaker

db_url = "postgressql://postgres:Phani@2931@localhost:5432/bharatfastapi"
engine = create_engine(db_url)
session = sessionmaker(autoflush=False,autocommit=False,bind=engine)