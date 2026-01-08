import requests

consulta = requests.get("https://api.github.com/repos/roberto-silva-dev/cursos-victall")

dicionario = consulta.json()

print("Url de clone:",dicionario.get("clone_url", "NAO EXISTE"))
print("Descrição:",dicionario.get("description", "NAO EXISTE"))
print("Linguagem:",dicionario.get("language", "NAO EXISTE"))
print("Branch padrão:",dicionario.get("default_branch", "NAO EXISTE"))
