import tkinter as tk

def Agregar():
    print("Agregar Grupo")

ventana = tk.Tk()
ventana.title("Agregar Grupo")
ventana.geometry("400x200")
ventana.resizable(0,0)
ventana.config(cursor="hand2")

#Label-Etiqueta
lbl_Bienvenido=tk.Label(ventana,text="Bienvenido(a)",font=("Arial", 11))
lbl_Bienvenido.grid(row=0, column=0)

lbl_cveGrupo=tk.Label(ventana,text="Clave del Grupo: ",font=("Arial", 11, "bold"))
lbl_cveGrupo.grid(row=1, column=0)

lbl_nomGru=tk.Label(ventana,text="Nombre del Grupo: ",font=("Arial", 11, "bold"))
lbl_nomGru.grid(row=2, column=0)

#Input-Entrada (Cajas de texto)
txt_cveGrupo=tk.Entry(ventana, width=20, font=("Arial", 12))
txt_cveGrupo.grid(row=1, column=1)

txt_nomGru=tk.Entry(ventana, width=20, font=("Arial", 12))
txt_nomGru.grid(row=2, column=1)

#Button - Botón
btn_agregar=tk.Button(ventana, text="Agregar", font=("Arial", 12, "bold"), bg="white", fg="black", command=Agregar)
btn_agregar.grid(row=3, column=1)

ventana.mainloop()