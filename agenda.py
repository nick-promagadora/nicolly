agenda = {
    "ruth":  "1111-3333",
    "iza": "6666-55555",
    "ana julia": "8888-22222",

}
nome = input("digite o nome do contato:")
if nome in agenda:
    print("agenda",agenda[nome])
else:
    print("contato não encontrado")
