Algoritmo TablasDeMultiplicar
	Definir numero_tabla, i, resultado Como Entero
	Escribir "Ingrese la tabla que desea (1-10)"
	Leer numero_tabla
	
	Mientras numero_tabla < 1 O numero_tabla > 10 Hacer
		Escribir "Error en numero"
		Escribir "Intente de nuevo"
		Leer numero_tabla
	FinMientras
	
	Escribir  "Generando Tablas de Multiplicar"
	Para i <- 1 Hasta 10 Con Paso 1 Hacer
		resultado <- numero_tabla * i
		Escribir numero_tabla, "X",i,"=",resultado
	FinPara
	Escribir "Fin de la generacion de las tablas"
FinAlgoritmo
