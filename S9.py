api_response={
    "status": 200,
    "user_data":{
        "id":12345,
        "username":"goku",
        "password":"kamejamejaaaa",
        "email":"goku.com",
        "is_active":True,
        "purchases":["Esfera del dragon luminosa","Monitor 4k","ControlPS5"],
        "settings":{
            "theme":"dark_blue",
            "language":"japanese",
        }
    }

}

#De la API nos llega la rsp y la procesamos
usuario=api_response["user_data"]
print("----------------------------------------------")
codigo = usuario.get("codigo_descuento","No tiene descuentos")
print(f"Codigo: {codigo}")

usuario["purchases"].append("Mouse en forma de dragon")
print("Update purchases:", usuario["purchases"])

print("\nConfiguraciones de Goku")
for key,value in usuario["settings"].items():
    print(f"-{key}: {value}")



