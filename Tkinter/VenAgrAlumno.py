import tkinter as tk

def Agregar():
    print("Éxito: Alumno Insertado")

ventana = tk.Tk()
ventana.title("Agregar Alumno")
ventana.geometry("400x200")
ventana.resizable(0,0)
ventana.config(cursor="hand2")

#Labels
lbl_Bienvenido=tk.Label(ventana,text="Bienvenido(a)",font=("Arial", 11))
lbl_Bienvenido.grid(row=0, column=0)

lbl_cveAlu=tk.Label(ventana,text="Clave del Alumno: ",font=("Arial", 11, "bold"))
lbl_cveAlu.grid(row=1, column=0)

lbl_nomAlu=tk.Label(ventana,text="Nombre del Alumno: ",font=("Arial", 11, "bold"))
lbl_nomAlu.grid(row=2, column=0)

lbl_edaAlu=tk.Label(ventana,text="Edad del Alumno: ",font=("Arial", 11, "bold"))
lbl_edaAlu.grid(row=3, column=0)

lbl_cveGru=tk.Label(ventana,text="Clave del Grupo: ",font=("Arial", 11, "bold"))
lbl_cveGru.grid(row=4, column=0)

#Inputs
txt_cveAlu=tk.Entry(ventana, width=20, font=("Arial", 12))
txt_cveAlu.grid(row=1, column=1)

txt_nomAlu=tk.Entry(ventana, width=20, font=("Arial", 12))
txt_nomAlu.grid(row=2, column=1)

txt_edaAlu=tk.Entry(ventana, width=20, font=("Arial", 12))
txt_edaAlu.grid(row=3, column=1)

txt_cveGru=tk.Entry(ventana, width=20, font=("Arial", 12))
txt_cveGru.grid(row=4, column=1)

#Button
btn_agregar=tk.Button(ventana, text="Agregar", font=("Arial", 12, "bold"), bg="white", fg="black", command=Agregar)
btn_agregar.grid(row=5, column=1)

ventana.mainloop()
