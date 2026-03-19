from pymongo import MongoClient as MC

conexion = MC("mongodb://localhost:27017/")
BD_Escuela1 = conexion["BD_Escuela1"]
Materias = BD_Escuela1["Materia"]

for materia in Materias.find({"cveMat":"6000"}):
    print(materia)

print("=== Buscar otra materia ===")
cveMat = input("Ingrese la clave de la materia a buscar: ")

for materia in Materias.find({"cveMat":cveMat}):
    print(materia)