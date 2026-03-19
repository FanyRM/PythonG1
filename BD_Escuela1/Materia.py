from pymongo import MongoClient as MC

#Cadena de conexión local
conexion = MC("mongodb://localhost:27017/")

#Seleccionar la base de datos
BD_Escuela1 = conexion["BD_Escuela1"]

#Seleccionar la colección
Materia = BD_Escuela1["Materia"]

#Consultar todos los documentos de la colección
for doc in Materia.find():
    print(doc)