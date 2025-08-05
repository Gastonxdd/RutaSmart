'''
Calcular comida, . San. milanesa, sanguche vegetariano y opcion sin tacc
Entrada excursión, según cual sea
Costo del micro, desde la terminal hasta la excursión
'''
import tkinter as tk
from tkinter import ttk

#Funcion que muestra el precio de la comida

def precio_comida (event):
    i=ingrese_comida.current()
    if i!=-1:
        Comida_mostrar.config(state="normal")
        Comida_mostrar.delete(0, tk.END)
        Comida_mostrar.insert(0, precios_comida[i])
        Comida_mostrar.config(state="readonly")

#Funcion que muestra el precio de la excursión

def precio_excursion (event):
    i=ingrese_excursion.current()
    if i!=-1:
        excursiones_mostrar.config(state="normal")
        excursiones_mostrar.delete(0, tk.END)
        excursiones_mostrar.insert(0, precios[i])
        excursiones_mostrar.config(state="readonly")
        
def suma_total():
    if ingrese_comida.current()==0:
        money_comida = 5500
    elif ingrese_comida.current() ==1:
        money_comida = 5000
    elif ingrese_comida.current()==2:
        money_comida = 6500
        
        
    if ingrese_excursion.current()==0:
        money_excursion = 57000
    elif ingrese_excursion.current()==1:
        money_excursion = 21000
    elif ingrese_excursion.current()==2:
        money_excursion = 25000

    money_transporte = int(ingrese_entradas.get())
    
    money_alumnos = int(ingrese_alumnos.get())

    sumas_totales = money_comida+money_excursion+money_transporte

    salida2.set(sumas_totales*money_alumnos)
    salida.set(sumas_totales)
    
#Definimos ventana
ventana = tk.Tk()
ventana.title("RutaSmart")
ventana.geometry("550x650")
ventana.configure(bg="#5df8c9")  # Azul claro, por ejemplo
#Titulo1
Titulo1 = tk.Label(ventana, text="¿TE VAS DE VIAJE Y ",font=("tahoma",20,"bold"))
Titulo1.pack(pady=10)
Titulo1.config(fg="red",bg="#5df8c9")

#división del primer titulo
Titulo11 = tk.Label(ventana, text="NO SABES CUÁNTO VAS A PAGAR?🌏",font=("tahoma",20,"bold"))
Titulo11.pack()
Titulo11.config(fg="red",bg="#5df8c9")

seccíon_texto = tk.Frame(ventana)
seccíon_texto.pack(pady=10)
seccíon_texto.config(bg="#FFF012")
#Titulo2
Bienvenida = tk.Label(seccíon_texto, text="BIENVENIDO A RUTASMART \U0001F44D",font=("tahoma",15,"bold","underline"))
Bienvenida.pack(pady=15)
Bienvenida.config(bg="#FFF012")
'''
que = tk.Label(seccíon_texto, text="¿Qué es?",font=("tahoma",10,"underline"))
que.pack(pady=10)
que.config(bg="#EED58F")
'''
esoes = tk.Label(seccíon_texto, text="Aplicación que calcula el costo de tus viajes de forma rápida, fácil y gratuita",font=("tahoma",10,"bold"))
esoes.pack()
esoes.config(bg="#FFF012")

Como = tk.Label(seccíon_texto, text="¿Cómo puedo usarlo?",font=("tahoma",10,"bold"))
Como.pack()
Como.config(bg="#FFF012")

#texto "seleccione excursión...bla bla"

asies = tk.Label(seccíon_texto, text="Seleccione excursión, precio del transporte, comida y cantidad",font=("tahoma",10,"bold"))
asies.pack(pady=5)
asies.config(bg="#FFF012")

asies2 =tk.Label(seccíon_texto, text=" de alumnos que viajan\U0001F602",font=("tahoma",10,"bold"))
asies2.pack(pady=5)
asies2.config(bg="#FFF012")

LINK = tk.Label(ventana, text="Mercadopago (LINK)")
LINK.pack(pady=15)
LINK.config(fg="#ff0800")

#seccion donde se encuentra todo lo de "Excursión"

frame_excursion=tk.Frame(seccíon_texto)
frame_excursion.pack(pady=10, padx=10)
frame_excursion.config(bg="#FFF012")
#texto "excursión"

excursion = tk.Label(frame_excursion, text="👀--Excursión--👀")
excursion.pack(side="left")
excursion.config(fg="black",bg="#F7EAA1")
#lista de excursiones y sus respectivos precios

excursiones=["Senderismo/Cabalgata-Uspallata","Arborismo-Villavicencio","Rafting-Rio Mendoza"]
precios=[57000,21000,25000]

#lista deplegable de las opciones de excursiooones (combobox)

ingrese_excursion = ttk.Combobox(frame_excursion,values=excursiones , state="readonly", width= 30)
ingrese_excursion.pack(padx= 40, side="left")

#lugar donde se mostrará el precio de las excursiones

excursiones_mostrar = tk.Entry(frame_excursion, state="readonly")
excursiones_mostrar.pack(side="right" ,pady=10, )
ingrese_excursion.bind("<<ComboboxSelected>>", precio_excursion)

#Sección de el trans  porte

frame_transporte=tk.Frame(seccíon_texto)#
frame_transporte.pack(padx=10)
frame_transporte.config(bg="#FFF012")
#texto "transporte"

entradas = tk.Label(frame_transporte, text="🚛--Precio Transporte--🚛")
entradas.pack(pady=10, anchor="w", side="left",padx=30)
entradas.configure(bg="#F7EAA1",fg="black")  # Azul claro, por ejemplo

#Entradas entry (XD)

ingrese_entradas = tk.Entry(frame_transporte)
ingrese_entradas.pack(pady=10, anchor="e")
ingrese_entradas.configure()

#sección de comida (cuadrado donde van ubicados todo lo de comida)

frame_comida = tk.Frame(seccíon_texto)
frame_comida.pack(pady=10)
frame_comida.config(bg="#FFF012")
#texto de "Comida"

Comida_text=tk.Label(frame_comida,text="🍔--Comida--🍔")
Comida_text.pack(pady=5,anchor="w",side="left")
Comida_text.config(fg="black",bg="#F7EAA1")
#se ponen en una lista los combos de comida y sus respectivos precios

Comida=["Sándwich normal de milanesa y gaseosa","Sándwich Vegguie con gaseosa","Sándwich para celiacos y gaseosa"]
precios_comida=[5500,5000,6500]

#selección de los tipos de commidas (Combobox)

ingrese_comida = ttk.Combobox(frame_comida,values=Comida , state="readonly",width=35)
ingrese_comida.pack(padx= 40, side="left")
 
#lugar donde se va a mostrar el preciio de la comida
 
Comida_mostrar = tk.Entry(frame_comida, state="readonly")
Comida_mostrar.pack(side="right" ,pady=10)
ingrese_comida.bind("<<ComboboxSelected>>", precio_comida)

#

salida2 = tk.StringVar()

#

alumnos_seccion=tk.Frame(seccíon_texto)
alumnos_seccion.pack(pady=5)
alumnos_seccion.config(bg="#FFF012")

#

alumnos_texto = tk.Label(alumnos_seccion,text = "☺--Cantidad de Alumnos--☺")
alumnos_texto.pack(side="left")

#

ingrese_alumnos = tk.Entry(alumnos_seccion)
ingrese_alumnos.pack(pady=5,padx=10,side="right")

#boton calcular (lee ahi pe, no mms)

boton_calcular=tk.Button(seccíon_texto, text="Calcular",command=suma_total)
boton_calcular.pack(pady=10)

#lugar donde se mostrará el resultado de todo

salida=tk.StringVar()

#

frame_resultado_mostrar = tk.Frame(seccíon_texto)
frame_resultado_mostrar.pack(pady=10)
frame_resultado_mostrar.config(bg="#FFF012")

#

frame_del_frame_resultado_alumnos=tk.Frame(frame_resultado_mostrar)
frame_del_frame_resultado_alumnos.pack(side="left")
frame_del_frame_resultado_alumnos.config(bg="#FFF012")

#

frame_del_frame_resultado_total=tk.Frame(frame_resultado_mostrar)
frame_del_frame_resultado_total.pack(side="right")
frame_del_frame_resultado_total.config(bg="#FFF012")

#

resultado_mostrar=()
resultado_mostrar = tk.Entry(frame_del_frame_resultado_alumnos ,textvariable=salida , state="readonly")
resultado_mostrar.pack(side="bottom",pady=5)

#

precio_por_persona = tk.Label (frame_del_frame_resultado_alumnos,text="↓Precio por persona↓",font=("tahoma",10,"bold"))
precio_por_persona.pack(pady=5,padx=15)
precio_por_persona.config(bg="#FFF012")

#

resultado_mostrar2=tk.Entry(frame_del_frame_resultado_total, textvariable=salida2, state="readonly")
resultado_mostrar2.pack(pady=5,padx=10,side="bottom")

#

precio_por_persona2 = tk.Label(frame_del_frame_resultado_total,text="↓Precio total↓",font=("tahoma",10,"bold"))
precio_por_persona2.pack(pady=5,padx=15,side="top")
precio_por_persona2.config(bg="#FFF012")

#comando que hace que la ventana se ejecute constantemente

ventana.mainloop()
