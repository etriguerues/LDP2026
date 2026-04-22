# Original codigo wet
#def fibonacci_iterativo(n):
    # Lógica manual de gestión de estados
    #a, b = 0, 1
    #for _ in range(n):
        # Estamos mutando variables en el mismo Contexto de Ejecución
        #temp = a
        #a = b
        #b = temp + b
   # return a

#print(f"Fibonacci(6) Iterativo: {fibonacci_iterativo(6)}")

#AHora vamos a resolver con recursividad
def fib_recursive(n):
    #Definimos el caso base ( el punto de quiebre)
    #El Caso Base (if n <= 1): Es el freno de emergencia. Si $n$ es $0$ o $1$, la función deja
    # de llamarse a sí misma y devuelve el valor directamente. Fibonacci(0) es 0 y Fibonacci(1)
    # es 1.
    if n<=1:
        return n
    #El Caso Recursivo (return f(n-1) + f(n-2)): Aquí es donde ocurre la "magia".
    # Para calcular el número actual, la función dice: "No sé el resultado, pero será la suma
    # de los dos anteriores". Entonces, abre dos nuevas versiones de sí misma para averiguarlo.
    return fib_recursive(n-1) + fib_recursive(n-2)
print(f"Fibonacci number(7): {fib_recursive(7)}")
#Como advertencia, la version DRY y elegante (recursiva) es menos eficiente para este caso, porque
#recalcula los valores muchas veces, entonces DRY no siempre es mas rapido, si no mas mantenible y claro
