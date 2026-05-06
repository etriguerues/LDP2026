import json
from collections import deque
print("++++++++++++++Iniciando rescate+++++++++++++++")
mapa_marte = [
    ["X", " ", "X"],
    [" ", "R", "X"],
    [" ", "X", "X"]
]
ubicacion_rover = mapa_marte[1][1]
if ubicacion_rover == "R":
    print("Rover Encontrado")
else:
    print("Rover No Encontrado")

pasos_seguir = deque(["Encienda Motor", "Acelerar", "Frene"])
pasos_seguir.appendleft("EscaneoTerreno")
paso_actual = pasos_seguir.popleft()
print(paso_actual)
if paso_actual == "EscaneoTerreno":
    print("Tarea 2 Superada")
else:
    print("Tarea 2 Fallida", paso_actual)

class NodoBinario:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None

raiz = NodoBinario("Bateria > 50%")
raiz.izquierda = NodoBinario("Ruta Larga y Segura")
raiz.derecha = NodoBinario("Ruta Corta y peligrosa")
bateria_actual = 80

ruta_elegida = ""

if bateria_actual > 50:
    ruta_elegida = raiz.izquierda.valor
else:
    ruta_elegida = raiz.derecha.valor
print("Ruta tomada: ", ruta_elegida)

reporte_mision = {
    "rover_id": "R-1234",
    "estado" : "Exitoso",
    "ruta_elegida": ruta_elegida,
    "pasos_restantes": list(pasos_seguir)
}
txt_json = json.dumps(reporte_mision)
print(txt_json)

if type(txt_json) == str and "R-1234" in txt_json:
    print("Rescate parcial exitoso")
else:
    print("Rescate no exitoso")


