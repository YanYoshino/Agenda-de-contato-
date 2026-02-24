def ver_contatos(contatos):
    print("\nLista de Contatos: ")
    if not contatos:
        print("Nenhum contato salvo.")
        return
    for indice, contato in enumerate(contatos, start=1):
        estrela = " ⭐" if contato["favorito"] else ""
        print(f"{indice}. {contato['nome']} - {contato['numero']}{estrela}")
        

def adicionar_contato(contatos, nome, numero):
    contato = {"nome": nome, "numero": numero, "favorito" : False}
    contatos.append(contato)
    print(f"{nome} foi adicionado(a) com sucesso")
    return

def editar_contato(contatos, indice_contato, novo_nome, novo_numero):
    indice_ajustado = indice_contato - 1
    if 0 <= indice_ajustado < len(contatos):
        contatos[indice_ajustado]["nome"] = novo_nome
        contatos[indice_ajustado]["numero"] = novo_numero
        print("Contato atualizado com sucesso")
    else:
        print("Índice inválido.")

def apagar_contato(contatos, indice_contato):
    indice_ajustado = indice_contato - 1
    if 0 <= indice_ajustado < len(contatos):
        contato_removido = contatos.pop(indice_ajustado)
        print(f"{contato_removido['nome']} foi removido com sucesso.")
    else:
        print("Índice inválido.")

def favorita_contato(contatos, indice_contato):
    indice_ajustado = indice_contato - 1
    if 0 <= indice_ajustado < len(contatos):
        contatos[indice_ajustado]["favorito"] = not contatos[indice_ajustado]["favorito"]
        print("Status de favorito alterado.")
    else:
        print("Índice inválido")


contatos = []
while True:
    print("Menu da Agenda de Contatos")
    print("1. Ver Agenda")
    print("2. Salvar Contato")
    print("3. Editar Contato")
    print("4. Apagar Contato")
    print("5. Favoritar Contato")
    print("6. Sair")

    try:
        escolha = int(input("Digite sua escolha: "))
    except ValueError:
        print("Digite apenas números.")
        continue

    if escolha == 1:
        ver_contatos(contatos)
        print()
    elif escolha == 2:
        ver_contatos(contatos)
        nome_contato = input("Digite o nome do contato que deseja adicionar: ")
        numero_contato = input("Digite o número do celular do contato: ")
        adicionar_contato(contatos, nome_contato, numero_contato)
        print()
    elif escolha == 3:
        ver_contatos(contatos)
        indice_contato = int(input("Digite o índice do contato que deseja editar: "))
        novo_nome = input("Digite o novo nome: ")
        novo_numero = input("Digite o novo número: ")
        editar_contato(contatos, indice_contato, novo_nome, novo_numero)
        print()
    elif escolha == 4:
        ver_contatos(contatos)
        indice_contato = int(input("Digite o índice do contato que deseja apagar: "))
        apagar_contato(contatos, indice_contato)
        ver_contatos(contatos)
        print()
    elif escolha == 5:
        ver_contatos(contatos)
        indice_contato = int(input("Digite o índice do contato que deseja favoritar ou desfavoritar : "))
        favorita_contato(contatos, indice_contato)
        ver_contatos(contatos)
        print()
    elif escolha == 6:
        break