aluno = {
    "nome": "nicolly",
    "idade": 11,
    "escola": "belvinda ribeiro",

}

print(aluno["nome"])
print(aluno["idade"])
print(aluno["escola"])

print(aluno)
 
aluno["curso"] = "maquiagem"
aluno["nome"] = "nicolly oliva"
del aluno["idade"]

print(aluno)
print(aluno.get("altura","Altura :1.57"))