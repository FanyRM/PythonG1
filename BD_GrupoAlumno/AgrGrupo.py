from pymongo import MongoClient as MC

conexion = MC("mongodb://localhost:27017/")
BD_GrupoAlumno = conexion["BD_GrupoAlumno"]
Grupo = BD_GrupoAlumno["Grupo"]

cveGru = input("Ingrese la clave del grupo: ")
nomGru = input("Ingrese el nombre del grupo: ")

Grupo.insert_one({"_id":cveGru, "cveGru":cveGru, "nomGru":nomGru})
print("Grupo Insertado")

print("Lista de Grupos")
for doc in Grupo.find():
    print(doc)
