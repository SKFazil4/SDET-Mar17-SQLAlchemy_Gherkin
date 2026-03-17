from sqlalchemy import create_engine, Integer, Column, String, update, delete
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine("mssql+pyodbc://ATMECSINLT-1507\\SQLEXPRESS/MyDatabase?driver=ODBC+Driver+17+for+SQL+Server&Trusted_Connection=yes&TrustServerCertificate=yes")

Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    standard = Column(String)

# Base.metadata.create_all(engine)
#
# student = [
#     Student(name = "Ali", standard="7th"),
#     Student(name = "Fatima", standard="9th"),
#     Student(name = "Rahul", standard="8th")
# ]
#
# session.add_all(student)
# session.commit()
