import mysql.connector
from mysql.connector import Error

def obtener_conexion():
    try:
        conexion = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="123456", 
            database="rpg_manager"
        )
        if conexion.is_connected():
            return conexion
    except Error:
        return None