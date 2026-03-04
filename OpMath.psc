Funcion resultado <- SumarNumeros(a,b)
	Definir resultado Como Real
	resultado <- a+b
FinFuncion
Algoritmo OpMath
	Definir opcioni Como Entero
	Definir n1,n2, total Como Real
	Escribir  "Ingrese el primer num"
	Leer n1
	Escribir  "Ingrese el segundo num"
	Leer n2
	
	Escribir  "MENU"
	Escribir "1. Suma"
	Escribir "2. Resta"
	Escribir "3. Multiplica"
	Escribir "Elija opcion 1,2,o 3"
	Leer opcioni
	
	Segun opcioni Hacer
		1: 
			total <- SumarNumeros(n1,n2)
			Escribir "La suma es", total
		2:
			total <- n1 -n2
			Escribir "La resta es :", total
		3:
			total <- n1*n2
			Escribir "La multiplicacion es :", total
			
		De Otro Modo:
			Escribir "ERROR, opcion invalida, probar de nuevo"
	FinSegun
FinAlgoritmo
