from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

DB_HOST = "162.222.225.87"
DB_PORT = 3306
DB_USER = "doc_care"
DB_PASSWORD = "doc_care@2025"
DB_NAME = "doc_care"

DATABASE_URL = "mysql+pymysql://doc_care:doc_care%402025@162.222.225.87:3306/doc_care"
# Create engine
engine = create_engine(DATABASE_URL, pool_pre_ping=True)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



#PYMYSQL CONNECTION TO MYSQL
# import pymysql
# import pymysql.cursors

# DB_HOST = "162.222.225.87"
# DB_PORT = 3306
# DB_USER = "doc_care"
# DB_PASSWORD = "doc_care@2025"
# DB_NAME = "doc_care"

# def get_db_connection():
#     return pymysql.connect(
#         host=DB_HOST,
#         port=DB_PORT,
#         user=DB_USER,
#         password=DB_PASSWORD,
#         database=DB_NAME,
#         cursorclass=pymysql.cursors.DictCursor
#     )


