import pymysql
from sql_crud_functions import *
import os
from dotenv import load_dotenv
load_dotenv()
def connect_db(func, query):
    conn = pymysql.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASS"),
        database='company'
    )
    cursor = conn.cursor()
    cursor.execute(query)
    func(cursor)
    conn.commit()
    cursor.close()
    conn.close()
