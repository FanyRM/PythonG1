from pymongo import MongoClient as MC

conexion = MC("mongodb://localhost:27017/")
BD_Escuela1 = conexion["BD_Escuela1"]
Materia = BD_Escuela1["Materia"]

#Insertar un Documento
Materia.insert_one({"cveMat":"6000","nomMat":"IOT"})
print("Materia Insertada")

print("Lista de Materias")
for doc in Materia.find():
    print(doc)