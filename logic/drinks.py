from .connection import get_connection
from models import DoUong
def get_drinks():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("Select * from drinks")
    database = cursor.fetchall()
    drinks = [DoUong(drink[0],drink[1], drink[2], drink[3]) for drink in database]
    # print(database)
    conn.commit()
    conn.close()
    return drinks
