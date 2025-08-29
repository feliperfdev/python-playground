produtos = []
categorias = []

def adicionarProduto(produto):
    produtos.append(produto)

def adicionarCategoria(categoria: str):
    if categoria.lower() not in categorias:
        categorias.append(categoria.lower())

def deletarProduto(nome_produto: str):
    for produto in produtos:
        if str(produto['nome']).lower() == nome_produto.lower():
            produtos.remove(produto)

def filtrarPorCategoria(categoria: str, usar_fn_filter=False):
    if usar_fn_filter:
        # Forma ALTERNATIVA para filtrar
        
        return filter(lambda produto: str(produto['categoria']).lower() == categoria.lower())

    return [produto for produto in produtos if str(produto['categoria']).lower() == categoria.lower()]

def soma_de_todos_os_precos(produtos):
    return sum(produto['preco'] for produto in produtos)

def mainRoutine():
    
    opcao = 0
    
    while opcao != -1:
        print('\n[1] - Adicionar produto')
        print('[2] - Deletar produto')
        print('[3] - Filtrar produtos')
        print('[4] - Resumo dos produtos')
        print('[5] - Sair do sistema')

        opcao = int(input("\nSelecione a opção: "))

        if opcao == 5:
            opcao = -1
            # Vai sair do sistema pois o while vai reconhecer opcao == -1
        
        if opcao == 1:

            nome = str(input("Nome do produto: "))
            categoria = str(input("Categoria do produto: "))
            preco = float(input("Preço do produto: "))

            produto = {
                'nome': nome,
                'categoria': categoria,
                'preco': preco,
            }

            adicionarProduto(produto)
            adicionarCategoria(categoria)

        if opcao == 2:
            nome_produto = str(input("Nome do produto para deletar: "))
            deletarProduto(nome_produto)
            print(f'Produto {nome_produto} deletado com sucesso!\n')
        
        if opcao == 3:
            print('Categorias dos produtos do mercado:\n')
            for cat in categorias:
                print(f'{cat}\n')
            
            categoria = str(input('Escolha a categoria de produto para filtrar: '))

            produtos_filtrados = filtrarPorCategoria(categoria)
            print(produtos_filtrados)

        if opcao == 4:
            print('Resumo dos produtos:\n')

            for produto in produtos:
                print(f'{produto["nome"]} - {produto["categoria"]} | R${produto["preco"]}')

            print(f'\nPreço total de todos os produtos: R${soma_de_todos_os_precos(produtos)}')

            print(f'\nMaior preço: {max(produtos, key=lambda p: p["preco"], default=None)}')
            print(f'Menor preço: {min(produtos, key=lambda p: p["preco"], default=None)}')

            for categoria in categorias:
                print(f'\nMaior preço em {categoria}: {max(filtrarPorCategoria(categoria), key=lambda p: p["preco"], default=None)}')
                print(f'Menor preço em {categoria}: {min(filtrarPorCategoria(categoria), key=lambda p: p["preco"], default=None)}\n')
                

mainRoutine()