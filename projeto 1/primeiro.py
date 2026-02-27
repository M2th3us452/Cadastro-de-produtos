def cadastro_produtos(estoque):
    nome = input("nome do produto: ").strip().lower()

    if nome in estoque:
        print("produto já cadastrado!\n")
        return
    
    quantidade = int(input("quantidade inicial: "))
    estoque[nome] = quantidade

    print("produto cadastrado com sucesso!\n")

def listar_produtos(estoque):  
    if not estoque:
        print("Nenhum produto cadastrado.\n")
        return
    
    print("\n--- ESTOQUE ATUAL ---")
    for produto, quantidade in estoque.items():
        print(f"{produto} - {quantidade} unidades")
        print()

def adicionar_estoque(estoque):
    nome = input("produto: ").strip().lower()

    if nome not in estoque:
        print("Produto não encontrado.\n")
        return
    
    quantidade = int(input("Quantidade a adicionar: "))
    estoque[nome] += quantidade
    print()

def remover_estoque(estoque):
    nome = input("produto: ").strip().lower()

    if nome not in estoque:
        print("produto não encontrado!.\n")
        return
    
    quantidade = int(input("Quantidade a remover: "))

    if quantidade > estoque[nome]:
        print("Quantidade insuficiente em estoque.\n")
        return

    estoque[nome] -= quantidade
    print("Estoque atualizado.\n")
    
    print()

def produtos_estoque_baixo(estoque):
    print("\n--- PRODUTOS COM ESTOQUE BAIXO (menos de 5) ---")

    encontrou = False
    for produto, quantidade in estoque.items():
        if quantidade < 5:
            print(f"{produto} - {quantidade} unidades")
            encontrou = True

    if not encontrou:
            print("Nenhum produto com estoque baixo.")

    print()

def menu():
    estoque = {}    

    while True:
        print("==== CONTROLE DE ESTOQUE ====")
        print("1 - Cadastrar produto")
        print("2 - Listar produtos")
        print("3 - Adicionar estoque")
        print("4 - Remover estoque")
        print("5 - Ver produtos com estoque baixo")
        print("6 - Sair")

        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            cadastro_produtos(estoque)
        elif opcao == "2":
            listar_produtos(estoque) 
        elif opcao == "3":
            adicionar_estoque(estoque)    
        elif opcao == "4":
            remover_estoque(estoque) 
        elif opcao == "5":
            produtos_estoque_baixo(estoque)   
        elif opcao == "6":
            print("Saindo do sistema...")    
            break
        else:
            print("Opcção inválida!.\n")   

menu()            




        


    
