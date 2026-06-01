estudiantes_db = [
    {
        "nombre": "Ana Gómez",
        "notas": [8.5, 9.0, 10.0],
        "ponderacion": 3
    },
    {
        "nombre": "Carlos Pérez",
        "notas": [7.0, 5, 8.0],
        "ponderacion": 3
    },
    {
"nombre": "Carlos Pérez",
        "notas": [9.0, 9.5],
        "ponderacion": 2
    },
    {
        "nombre": "Sofía Ruiz",
        "notas": [],
        "ponderacion": 0
    },
    {
        "nombre": "Juan Torres",
        "notas": "8.0, 9.0",
        "ponderacion": 2
    },
    {
        "nombre": "María López",
        "notas": [10.0, 9.5, 9.0],
        "ponderacion": 3
    }
]


def procesar_estudiante(estudiante):
    nombre = estudiante["nombre"]
    notas = estudiante["notas"]
    ponderacion = estudiante["ponderacion"]

    # Intenta sumar y promediar
    suma_notas = sum(notas)
    promedio = suma_notas / len(notas)

    print(f"Estudiante: {nombre} | Promedio: {promedio:.2f} | Ponderación: {ponderacion}")
    return promedio


def ejecutar_sistema_procesamiento(funcion_procesar):
    print("\n" + "=" * 60)
    print(" INICIANDO PROCESAMIENTO EN LOTE DE CALIFICACIONES")
    print("=" * 60)

    exitos = 0
    fallidos = 0

    for idx, est in enumerate(estudiantes_db, 1):
        print(f"\n[Registro #{idx}] Procesando...")
        try:
            # Llamamos a la función provista
            resultado = funcion_procesar(est)
            if resultado is not None:
                exitos += 1
            else:
                fallidos += 1
        except Exception as e:
            print(f"❌ ¡COLAPSO CRÍTICO! El programa se detuvo por un error no manejado: {type(e).__name__} - {e}")
            print("El procesamiento en lote se ha cancelado debido a la inestabilidad del software.")
            return

    print("\n" + "=" * 60)
    print(" RESUMEN DE EJECUCIÓN")
    print("=" * 60)
    print(f"Registros procesados exitosamente: {exitos}")
    print(f"Registros fallidos (controlados):  {fallidos}")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    ejecutar_sistema_procesamiento(procesar_estudiante)