from tkinter import*
from tkinter import messagebox as MessageBox

ventana=Tk()
ventana.geometry("400x400")

ventana.title("convertidor")

encabezado=Label(ventana,text="convertidor de Km a millas")
encabezado.config(
	fg="White",
	bg="lightBlue",
	font=("Open Sans",18),
	padx=5,
	pady=5
	)
encabezado.pack(anchor=N)

Label(ventana,text="").pack()

campo1=Entry(ventana,justify="center")
campo1.pack(anchor=CENTER)

def get_number():
	try:
		valor = campo1.get()
		numero = float(valor)
		valor_milla = 0.621
		resultado = numero*valor_milla
		MessageBox.showinfo("El resultado es", f"{resultado} millas")
	except:
		MessageBox.showerror("Error, ingresa un numero")
		

boton= Button(ventana,text = "ejecutar",command=get_number)
boton.pack(anchor=CENTER)

ventana.mainloop()	