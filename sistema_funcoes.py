from sistema_salvo import carregar_dados, salvar_dados

colaboradores = carregar_dados()

def cadastrar():
    nome = input("Insira o nome do colaborador: ")
    if nome == "":
        print("Nome não pode ser vazio. Tente novamente.")
        return

    try:
        id_colaborador = int(input("ID: "))
    except ValueError:
        print("Erro: O ID deve ser apenas números!")
        return

# --- Validação de ID duplicado ---
    for pessoa in colaboradores:
        if pessoa["ID"] == id_colaborador:
            print(f"Erro: O ID {id_colaborador} já pertence a {pessoa['Nome']}!")
            return

    cadastro = {
        "ID": id_colaborador,
        "Nome": nome,
        "Setor": input("Setor: ").lower(),
        "Cargo": input("Cargo: ")
    }
    colaboradores.append(cadastro)
    salvar_dados(colaboradores)
    print("Colaborador adicionado com sucesso!")

def listar():
    print("\n=== LISTA DE COLABORADORES ===")
    for pessoa in colaboradores:
        print(f"ID: {pessoa['ID']} | Nome: {pessoa['Nome']} | Setor: {pessoa['Setor']} | Cargo: {pessoa['Cargo']}")
    print(f"Total de colaboradores: {len(colaboradores)}")

def buscar():
    try:
        busca_id = int(input("Insira o ID do colaborador que deseja buscar: "))
    except ValueError:
        print("Erro: O ID deve ser apenas números!")
        return

    encontrado = False
    for pessoa in colaboradores:
        if pessoa["ID"] == busca_id:
            print(f"ID: {pessoa['ID']} | Nome: {pessoa['Nome']} | Setor: {pessoa['Setor']} | Cargo: {pessoa['Cargo']}")
            encontrado = True
            break
    if not encontrado:
        print("Colaborador não encontrado.")

def editar():
    try:
        busca_id = int(input("Insira o ID do colaborador que deseja editar: "))
    except ValueError:
        print("Erro: O ID deve ser apenas números!")
        return

    for pessoa in colaboradores:
        if pessoa["ID"]== busca_id:
            print(f"ID: {pessoa['ID']} | Nome: {pessoa['Nome']} | Setor: {pessoa['Setor']} | Cargo: {pessoa['Cargo']}")
            pessoa["Nome"] = input("Novo nome (deixe em branco para manter o atual): ") or pessoa["Nome"]
            pessoa["Setor"] = input("Novo setor (deixe em branco para manter o atual): ") or pessoa["Setor"]
            pessoa["Cargo"] = input("Novo cargo (deixe em branco para manter o atual): ") or pessoa["Cargo"]
            salvar_dados(colaboradores)
            print("Colaborador atualizado com sucesso!")
            return
    print("Colaborador não encontrado.")

def excluir():
    try:
        busca_id = int(input("Insira o ID do colaborador que deseja excluir: "))
    except ValueError:
        print("Erro: O ID deve ser apenas números!")
        return
    for i, pessoa in enumerate(colaboradores):
        if pessoa["ID"] == busca_id:
            print(f"ID: {pessoa['ID']} | Nome: {pessoa['Nome']} | Setor: {pessoa['Setor']} | Cargo: {pessoa['Cargo']}")
            confirmacao = input("Tem certeza que deseja excluir este colaborador? (s/n): ").lower()
            if confirmacao == "s":
                colaboradores.pop(i)
                salvar_dados(colaboradores)
                print("Colaborador excluído com sucesso!")
            else:
                print("Exclusão cancelada.")
            return
    print("Colaborador não encontrado.")

def setor():
    encontrados = []
    try:
        busca_setor = input("Insira o setor que deseja buscar: ").lower()
    except ValueError:
        print("Erro: O setor deve ser uma string!")
        return
    for pessoa in colaboradores:
        if pessoa["Setor"].lower() == busca_setor:
            encontrados.append(pessoa)
    if encontrados:
        print(f"\n=== COLABORADORES DO SETOR '{busca_setor}' ===")
        for pessoa in encontrados:
            print(f"ID: {pessoa['ID']} | Nome: {pessoa['Nome']} | Setor: {pessoa['Setor']} | Cargo: {pessoa['Cargo']}")
    else:
        print("Nenhum colaborador encontrado para o setor especificado.")


# -----Menu Principal-----
while True:
    print("\n=== SISTEMA DE GESTÃO ===")
    print("1 - Cadastrar | 2 - Listar | 3 - Buscar | 4 - Setor | 5 - Editar | 6 - Excluir | 7 - Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar()
    elif opcao == "2":
        listar()
    elif opcao == "3":
        buscar()
    elif opcao == "4":
        setor()
    elif opcao == "5":
        editar()
    elif opcao == "6":
        excluir()
    elif opcao == "7":
        print("Saindo do sistema...")
        break
    else:
        print("Opção inválida. Digite uma opção do 1 ao 7.")