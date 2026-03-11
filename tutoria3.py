#1.CONSTANTES
IMPUESTO_IVA = 0.13
BONO_DE_BIENVENIDA = 5

#2.VARIABLES PRIMITIVAS
nombre_cliente = "Trigueros";
edad_cliente = 18
saldo_billetera = 50.5
es_sucriptor_premium = True

#3.DATOS COMPUESTOS
carrito_de_compras = ["Mouse","MicroSD"]

perfil_cliente= {
    "username":"etriguer",
    "correo":"etriguer@.com",
    "nivel_seguridad":2
}

print ("---ESTADO INICIAL DE MEMORIA----")
print("Cliente:",nombre_cliente)
print("SaldoInicial:",saldo_billetera)
print("Carrito de Compras:",carrito_de_compras)


print("\n Aplicar el bono y agregar productos al carrito")
saldo_billetera = saldo_billetera + BONO_DE_BIENVENIDA
carrito_de_compras.append("Tarjeta Grafica")
print ("---ESTADO FINAL DE MEMORIA----")
print("SaldoFinal:",saldo_billetera)
print("Carrito de Compras actualizado:",carrito_de_compras)
print("Perfil del usuario:", perfil_cliente)
