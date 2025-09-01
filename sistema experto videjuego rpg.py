import tkinter as tk
from tkinter import ttk

def Mejor_recomendacion (recursos, estado_personaje, salud_enemigo, aliados):
    recursos = str(recursos)
    estado_personaje = str(estado_personaje)
    salud_enemigo = int(salud_enemigo)
    aliados = bool(aliados)

    if estado_personaje == "al máximo":
        return "lo mejor es atacar"
    
    elif estado_personaje == "medio":
        if salud_enemigo > 25:
            if aliados == True:
                return "lo mejor es atacar, recuerda la ayuda de tus aliados"
            elif aliados == False:
                if recursos == "muchos":
                    return "puedes curarte"
                elif recursos == "algunos":
                    return "gardalos para más tarde, pero curarte también es una opción, ataca con precaución"
                elif recursos == "pocos":
                    return "guardalos para cuando los necesites, ataca con precaución"
                elif recursos == "ninguno":
                    return "ataca con mucha precaución"
                
        elif 0 < salud_enemigo <= 25:
            return "Ataca!, ya lo tienes"
        
    elif estado_personaje == "bajo":
        if salud_enemigo > 25:
            if aliados == True:
                if recursos == "ninguno":
                    return "apoyate mucho en tus aliados, ellos son tu único sustento en este momento"
                elif recursos == "muchos" or  recursos == "algunos" or recursos == "pocos":
                    return "CURATE"
            if aliados == False:
                if recursos == "ninguno":
                    return "cuidate mucho y preparate para la derrota, es muy probable"
                elif recursos == "muchos" or  recursos == "algunos" or recursos == "pocos":
                    return "CURATE!, estas solo contra él"


        elif 0 < salud_enemigo <= 25:
            if aliados == True:
                if recursos == "ninguno":
                    return "es un todo o nada ahora, ya casi, usa a tus aliados"
                elif recursos == "muchos" or  recursos == "algunos" or recursos == "pocos":
                    return "CURATE, ya lo tienes"
            if aliados == False:
                if recursos == "ninguno":
                    return "Es un todo o nada en este momento, preparate"
                elif recursos == "muchos" or  recursos == "algunos" or recursos == "pocos":
                    return "CURATE!, ya lo tienes"
        



def calcular():
    try:
        salud_enemigo = int(entry_salud.get())
    except:
        label_resultado.config(text="Ingresa un número válido en salud del enemigo")
        return
    

    recursos = combo_recursos.get()
    aliados = bool(var.get())

    estado_personaje = combo_estado.get()

    resultado = Mejor_recomendacion(recursos, estado_personaje, salud_enemigo, aliados)
    if resultado:
        label_resultado.config(text=f"Recomendación: {resultado}")
    else:
        label_resultado.config(text="No se cumple ninguna regla")



ventana = tk.Tk()
ventana.title("Sistema Experto - Videojuego")
ventana.geometry("400x300")


label1 = tk.Label(ventana, text="Porcentaje de la salud del enemigo:")
label1.pack(pady=5)
entry_salud = tk.Entry(ventana)
entry_salud.pack(pady=5)

label2 = tk.Label(ventana, text="recursos:")
label2.pack(pady=5)
combo_recursos = ttk.Combobox(ventana, values=["muchos", "algunos", "pocos", "ninguno"])
combo_recursos.pack(pady=5)

label3 = tk.Label(ventana, text="estado del personaje:")
label3.pack(pady=5)
combo_estado = ttk.Combobox(ventana, values=["al máximo", "medio", "bajo"])
combo_estado.pack(pady=5)


var = tk.IntVar(value=0)  
check = tk.Checkbutton(ventana, text="¿Tiene aliados?", variable=var)
check.pack(pady=10)


btn = tk.Button(ventana, text="Recomendar", command=calcular)
btn.pack(pady=10)

label_resultado = tk.Label(ventana, text="", wraplength=350, justify="center")
label_resultado.pack(pady=20)

ventana.mainloop()