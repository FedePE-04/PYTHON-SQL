import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="toor",
    database = "pysql" #db che intendo utilizzare
)


#ordinare i dati per ordine alfabetico discendente con DESC(ossia dall'ultimo al primo) in base al nome
# query = "SELECT * FROM clienti ORDER BY nome DESC"

#SE AGGIUNGO LIMIT 1, DECIDO QUANTI ELEMENTI(RIGHE) AL MASSIMO VOGLIO VISUALIZZARE

cursor = db.cursor()


# cursor.execute(query)
# result = cursor.fetchall()
# for riga in result:
#     print(riga)

#DELETE PER ID
# query = "DELETE FROM clienti WHERE id = 4 "
# print("Numero di righe cancellate ", cursor.rowcount)
# cursor.execute(query)


#DELETE CON CAMPI SPECIFICATI
# query = "DELETE FROM clienti WHERE nome = %s AND cognome = %s"
# valore = ("Sofia", "Coglionisco")
# cursor.execute(query, valore)
# db.commit()
# print("Numero di righe cancellate ", cursor.rowcount)

#inserimento multiplo
query = "INSERT INTO clienti(nome,cognome) VALUES (%s,%s)"
values = [
    ("Luana","Luna"),
    ("Pietro","Mettersingioco"),
    ("Jonnhy", "Tappooo"),
    ("Francesco","Leccaculelli")
]
cursor.executemany(query, values) #per inserimenti multipli, executemany
print("Numero di righe inserite", cursor.rowcount)
db.commit()

#eliminazione valori multipli grazie ad IN
# query = "DELETE FROM clienti WHERE id IN (6,7,8,9)"
# cursor.execute(query)
# db.commit()
# print("Numero di righe cancellate ", cursor.rowcount)
