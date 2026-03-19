from pymongo import MongoClient as MC

conexion = MC("mongodb://localhost:27017/")
BD_GrupoAlumno = conexion["BD_GrupoAlumno"]
Grupo = BD_GrupoAlumno["Grupo"]

cveGru = input("Ingrese la clave del grupo a eliminar: ")

Grupo.delete_one({"cveGru":cveGru})
print("Grupo Eliminado")

print("Lista de Grupos")
for doc in Grupo.find():
    print(doc)
