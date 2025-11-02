import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="toor",
    database = "pysql" #db che intendo utilizzare
)

cursor = db.cursor()

#CREAZIONE TABELLA
# query = "CREATE TABLE temporanea (nome VARCHAR(255),cognome VARCHAR(255))"
# cursor.execute(query)

#ELIMINAZIONE TABELLA: IF EXIST SI ASSICURA 
# CHE LA TABELLA ESISTA PRIMA 
# DELL'ELIMINAZIONE A SCANSO DI ERRORI
query = "DROP TABLE IF EXISTS temporanea"
cursor.execute(query)