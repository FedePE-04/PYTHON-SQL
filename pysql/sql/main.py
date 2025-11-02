import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="toor",
    database = "pysql" #db che intendo utilizzare
)

cursor = db.cursor() #cursore che punta al db corrente
#cursor.execute("CREATE DATABASE pysql") PER CREARE NUOVO DATABASE


# cursor.execute("SHOW DATABASES")   MOSTRARE I DATABASE PRESENTI
# for x in cursor:
#     print(x)

#cursor.execute("CREATE TABLE clienti(id INT AUTO_INCREMENT PRIMARY KEY, nome VARCHAR(255))") CREARE TABELLA

#cursor.execute("SHOW TABLES") MOSTRARE TABELLE
# for x in cursor:
#   print(x)

#cursor.execute("ALTER TABLE clienti ADD cognome VARCHAR(255)") AGGIUNGERE UN CAMPO A UNA TABELLA

#inserimento singolo:
# query ="INSERT INTO clienti(nome,cognome) VALUES (%s,%s)"
# values = ("Marco","Buccini")
# cursor.execute(query, values)




#con cursor eseguo le operazione nel database, le query
#con commit rendo le operazioni effettive

#inserimento multiplo
# query = "INSERT INTO clienti(nome,cognome) VALUES (%s,%s)"
# values = [
#     ("Francesco","Bocazzi"),
#     ("Francesco","AAAAHH")
# ]
# cursor.executemany(query, values) #per inserimenti multipli, executemany

#inserimento singolo + restituzione id creato:
# query ="INSERT INTO clienti(nome,cognome) VALUES (%s,%s)"
# values = ("Sofia","Coglionisco")
# cursor.execute(query, values)
# print("id riga inserita: ", cursor.lastrowid) #ricevere l'ultimo id creato in console

#parte in sql
# query = "SELECT * FROM clienti"
# cursor.execute(query)

# #parte in python: restituzione di tutte le righe
# result = cursor.fetchall() #prende tutte le righe
# for riga in result:
#     print(riga)
# db.commit()

#restituzione una sola riga
# query = "SELECT * FROM clienti"
# cursor.execute(query)
# result = cursor.fetchone() #restituisce la prima riga
# for riga in result:
#     print(riga)
# db.commit()

#grazie al fetchall e fetchone
#il ciclo for può anche non essere utilizzato:
#print(result) anzichè  
# # for riga in result:
#     print(riga)

#Restituzione di specifichi campi di tutte le righe:
# query = "SELECT id,cognome FROM clienti"
# cursor.execute(query)
# result = cursor.fetchall() #prende tutte le righe
# for riga in result:
#     print(riga)

query = "SELECT * FROM clienti WHERE cognome = 'Luna' AND nome = 'Fede'"
cursor.execute(query)
result = cursor.fetchall() #prende tutte le righe
for riga in result:
    print(riga)
db.commit()

