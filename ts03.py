#CONSTANTES
IMPUESTO_IVA = 0.13
BONO_BIENVENIDA = 50.00

# VARIABLES PRIMITIVAS
nombre_cliente = "Erick"
edad_cliente = 15
saldo_billetera = 150.50
es_suscriptor_premium = True

#COMPUESTOS
carrito_compras = ["Teclado", "Mouse","Tarjeta de Video"]

perfil_usuario = {
    "username" : "triguer123",
    "correo" : "triguer@ues.com",
    "nivel_seguridad" : 2
}

print("---ESTADO INICIAL DE LA MEMORIA---")
print("Cliente:",nombre_cliente)
print("Saldo Init:",saldo_billetera)
print("Carrito:",carrito_compras)


print("\n ....Aplicando bono de bienvenida y agregando nuevo producto")
saldo_billetera = saldo_billetera + BONO_BIENVENIDA
print("************Valida el nuevo saldo ***************************** \n",saldo_billetera)


carrito_compras.append("Monitor de 60 plg")

print("---ESTADO FINAL DE LA MEMORIA---")
print("Nuevo Saldo",saldo_billetera)
print("Carrito Actualizado:",carrito_compras)
print("Perfil user:", perfil_usuario)