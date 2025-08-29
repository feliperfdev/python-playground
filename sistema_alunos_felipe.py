alunos: list[dict] = []
opcao = 0

def adicionar_aluno(aluno: dict):
    try:
        if aluno.get('nome') == None or aluno.get('idade') == None or aluno.get('nota') == None:
            raise TypeError
        alunos.append(aluno)
    except:
        print("Error")

def remover_aluno(nome: str):
    for aluno in alunos:
        try:
            if aluno['nome'] == nome:
                alunos.remove(aluno)
        except:
            continue

def listar_alunos() -> list[dict]:
    return alunos

def buscar_aluno(nome: str) -> dict:
    for aluno in alunos:
        try:
            if aluno['nome'] == nome:
                return aluno
        except:
            return {}
        
while True:
    print("Selecione a opção")

    print("\n1 - Adicionar aluno")
    print("2 - Remover aluno")
    print("3 - Listar alunos")
    print("4 - Buscar aluno na lista")

    opcao = int(input("\nOpção: "))

    if opcao == 1:
        nome = str(input("Nome: "))
        idade = int(input("Idade: "))

        adicionar_aluno({'nome': nome, 'idade': idade})

    if opcao == 2:
        nome = str(input("Nome: "))

        remover_aluno(nome)

    if opcao == 3:
        print(listar_alunos())
    
    if opcao == 4:
        nome = str(input("Nome: "))

        print(buscar_aluno(nome))
