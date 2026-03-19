from pymongo import MongoClient as MC

conexion = MC("mongodb://localhost:27017/")
BD_Escuela1 = conexion["BD_Escuela1"]
Materias = BD_Escuela1["Materia"]

cveMat = input("Escribe la clave de la Materia: ")
resultado = list(Materias.find({"cveMat":cveMat}))

if(len(resultado) == 0):
    print("Materia No Encontrada, la materia no existe, no la busques mas")
else:
    for materia in resultado:
        print(materia)