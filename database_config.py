from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Engine helps in seeting which DB to use (say, Postgres, SQL, etc.). Also for helps with username and password of the choosen DBMS

# db_url = "<dbms_name>://<username>:<password>@<url>:<port_number>/<db_name>"
db_url = "postgresql://postgres:password@127.0.0.1:5432/postgres"

engine = create_engine(db_url)

session = sessionmaker(autocommit = False, autoflush = False, bind = engine)