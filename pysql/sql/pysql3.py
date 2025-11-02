import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="toor",
    database = "pysql" #db che intendo utilizzare
)

cursor = db.cursor()

#inserimento multiplo
# query = "INSERT INTO clienti(nome,cognome) VALUES (%s,%s)"
# values = [
#     ("Luana","Luna"),
#     ("Pietro","Mettersingioco"),
#     ("Jonnhy", "Tappooo"),
#     ("Francesco","Leccaculelli")
# ]
# cursor.executemany(query, values) #per inserimenti multipli, executemany
# print("Numero di righe inserite", cursor.rowcount)
# db.commit()

# query = "UPDATE clienti SET nome = 'FedeBanana' WHERE id = 3"
# cursor.execute(query)
# db.commit()
# print("Righe modificate: ", cursor.rowcount)


#UPDATE, in modo sicuro
# query = "UPDATE clienti SET nome = %s WHERE id = %s"
# values = ("gigio", 11)
# cursor.execute(query,values)
# db.commit()
# print("Righe modificate: ", cursor.rowcount)

#Aggiungi colonna
# try:
#     query = "ALTER TABLE clienti ADD COLUMN citta INT"
#     cursor.execute(query)
#     db.commit()
#     print("modifica effettuata con successo")
# except Exception as errorone:
#     print("Modifica non effettuata", (errorone))


#eliminazione colonna
# try:
#     query = "ALTER TABLE clienti DROP COLUMN citta "
#     cursor.execute(query)
#     db.commit()
#     print("Eliminazione effettuata con successo")
# except Exception as errorone:
#     print("Eliminazione non effettuata", (errorone))

# try:
#     query = "CREATE TABLE citta (id INT AUTO_INCREMENT PRIMARY KEY, nomeCitta VARCHAR(255))"
#     cursor.execute(query)  
#     db.commit()
#     print("Creazione andata!")
# except Exception as errorone:
#     print("ERRORONEE:", errorone)


#inserimento multiplo
# query = "INSERT INTO clienti(nome,cognome,citta) VALUES (%s,%s,%s)"
# values = [
#     ("Silvana","Ruggieri",1),
#     ("Marina","Baiocco",2),
#     ("Carmine","Ronci",3),
#     ("Massimo","Ricciardi",4)
# ]
# cursor.executemany(query, values) #per inserimenti multipli, executemany
# print("Numero di righe inserite", cursor.rowcount)
# db.commit()

# #JOIN: l'utilizzo dello slash indica al programma 
# # che si sta andando a capo in quanto 
# # le join sono tendenzialmente lunghe
# query = "SELECT \
#     nome,cognome,citta.nomeCitta\
#     FROM clienti JOIN citta ON clienti.citta = citta.id"

# cursor.execute(query)
# result = cursor.fetchall() #prendo tutte le righe per stamparle su terminale
# for riga in result:
#     print(riga)


#LEFT JOIN : LA TABELLA DOPO IL FROM E' QUELLA A SINISTRA QUELLA DOPO IL LEFT JOIN E' LA TABELLA DI DESTRA
# query = "SELECT \
#     nome,cognome,citta.nomeCitta\
#     FROM clienti\
#           LEFT JOIN citta ON clienti.citta = citta.id"

# cursor.execute(query)
# result = cursor.fetchall() #prendo tutte le righe per stamparle su terminale
# for riga in result:
#     print(riga)

#RIGHT JOIN: PERMETTE DI AVERE SOLAMENTE LE CORRISPONDENZE DELLA TABAELLA DI DESTRA, QUINDI NON CI SARANNO "NONE"
query = "SELECT \
    nome,cognome,citta.nomeCitta\
    FROM clienti\
          RIGHT JOIN citta ON clienti.citta = citta.id"

cursor.execute(query)
result = cursor.fetchall() #prendo tutte le righe per stamparle su terminale
for riga in result:
    print(riga)
