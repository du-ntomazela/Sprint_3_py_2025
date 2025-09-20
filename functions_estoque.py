from collections import deque
import pandas as pd
import datetime as dt
import time
from functions_consulta import busca_sequencial, busca_binaria, merge_sort, quick_sort

# Fila de Adição de Produtos usando deque
fila_adicao = deque()

# Função de Adição de Produto
def add_product():
    try:
        new_product = {}
        
        new_product['nome_produto'] = input("Digite o nome do produto: ")
        new_product['quantidade'] = int(input("Digite a quantidade do produto: "))
        new_product['preco'] = float(input("Digite o preço do produto: "))
        new_product['data_entrada'] = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Adiciona o produto à fila de adição (deque)
        fila_adicao.append(new_product)
        print("Produto adicionado à fila. O estoque será atualizado quando você chamar a função 'sair()'.")
    except Exception as e:
        print(f"Erro ao adicionar produto: {e}")

# Função de Exibição do Estoque Atual
def view_stock():
    try:
        stock_df = pd.read_excel('./Base de Dados/base_de_dados_estoque.xlsx')
        print("\n--- Estoque Atual ---")
        print(stock_df)
    except FileNotFoundError:
        print("Arquivo de estoque não encontrado.")
    except Exception as e:
        print(f"Erro ao ler o arquivo de estoque: {e}")

# Função de Remoção de Produto
def remove_product():
    try:
        stock_df = pd.read_excel('Base de Dados/base_de_dados_estoque.xlsx')
        
        product_name = input("Digite o nome do produto a ser removido: ")
        
        if product_name in stock_df['nome_produto'].values:
            stock_df = stock_df[stock_df['nome_produto'] != product_name]
            stock_df.to_excel('Base de Dados/base_de_dados_estoque.xlsx', index=False)
            print("Produto removido com sucesso.")
        else:
            print("Produto não encontrado no estoque.")
    except FileNotFoundError:
        print("Arquivo de estoque não encontrado.")
    except Exception as e:
        print(f"Erro ao remover produto: {e}")

# Função de Atualização de Quantidade de Produto
def update_product_quantity():
    try:
        stock_df = pd.read_excel('Base de Dados/base_de_dados_estoque.xlsx')
        
        product_name = input("Digite o nome do produto a ser atualizado: ")
        
        if product_name in stock_df['nome_produto'].values:
            new_quantity = int(input("Digite a nova quantidade do produto: "))
            stock_df.loc[stock_df['nome_produto'] == product_name, 'quantidade'] = new_quantity
            stock_df.to_excel('Base de Dados/base_de_dados_estoque.xlsx', index=False)
            print("Quantidade do produto atualizada com sucesso.")
        else:
            print("Produto não encontrado no estoque.")
    except FileNotFoundError:
        print("Arquivo de estoque não encontrado.")
    except Exception as e:
        print(f"Erro ao atualizar quantidade do produto: {e}")

# Função de Processamento da Fila (Finaliza Adição e Registra Movimento)
def sair(teste=1):
    try:
        stock_df = pd.read_excel('Base de Dados/base_de_dados_estoque.xlsx')
        consumo_df = pd.read_csv('Base de Dados/consumo_insumos_simulado.csv', sep=",") if pd.io.common.file_exists('Base de Dados/consumo_insumos_simulado.csv') else pd.DataFrame(columns=['Nome Insumo', 'Quantidade Consumida', 'Data Consumo', 'Responsavel', 'Tipo Insumo'])
    except Exception as e:
        print(f"Erro ao carregar arquivos necessários: {e}")
        return

    try:
        # Verifique se a fila está vazia
        if len(fila_adicao) == 0:
            print("A fila está vazia. Nenhum produto foi adicionado.")
            return  # Se a fila estiver vazia, não continua o processo

        # Processa os itens na fila de adição e adiciona ao estoque
        for item in fila_adicao:
            stock_df = pd.concat([stock_df, pd.DataFrame([item])], ignore_index=True)
            
            # Cria o movimento para cada item na fila
            movimento = {
                'Nome Insumo': item['nome_produto'],
                'Quantidade Consumida': item['quantidade'],
                'Data Consumo': item['data_entrada'],
                'Responsavel': 'Sistema',  # Simulando o responsável
                'Tipo Insumo': "null"  # Tipo genérico para o exemplo
            }

            # Registra o movimento no arquivo de consumo de insumos
            consumo_df = pd.concat([consumo_df, pd.DataFrame([movimento])], ignore_index=True)

        # Atualiza o estoque com os novos produtos
        stock_df.to_excel('Base de Dados/base_de_dados_estoque.xlsx', index=False)   
        
        # Salva os dados de consumo no arquivo CSV
        consumo_df.to_csv('Base de Dados/consumo_insumos_simulado.csv', index=False)

        print("Produtos da fila adicionados ao estoque e movimento registrado.")

    except FileNotFoundError:
        print("Arquivo de estoque ou de consumo não encontrado.")
    except Exception as e:
        print(f"Erro ao processar a fila: {e}")
        if teste == 0:
            print("O sistema irá tentar reiniciar o processo de lançamento em 5 segundos...")
            time.sleep(5)
            sair()
        else:
            print("O sistema encontrou um erro e não pode continuar. Execução abortada (conteúdo da fila perdido)")

    # Limpa a fila após processar
    fila_adicao.clear()

# Função principal para teste de busca e ordenação
def testar_busca_ordenacao():
    # Carregar os dados do arquivo
    try:
        dados_consumo = pd.read_csv('Base de Dados/consumo_insumos_simulado.csv').to_dict(orient='records')
    except FileNotFoundError:
        print("Arquivo de consumo não encontrado.")
        return
    
    if not dados_consumo:
        print("Nenhum dado carregado.")
        return
    
    # Ordenar os dados com Merge Sort
    print("Ordenando com Merge Sort...")
    merge_sort(dados_consumo)
    print("Dados ordenados com Merge Sort:")
    for item in dados_consumo[:5]:  # Mostrar os primeiros 5 itens para verificação
        print(item)

    # Ordenar os dados com Quick Sort
    print("\nOrdenando com Quick Sort...")
    quick_sort(dados_consumo, 0, len(dados_consumo) - 1)
    print("Dados ordenados com Quick Sort:")
    for item in dados_consumo[:5]:  # Mostrar os primeiros 5 itens para verificação
        print(item)

    # Testar busca sequencial e binária
    insumo_busca = "Reagente A"
    posicao_sequencial = busca_sequencial(dados_consumo, insumo_busca)
    posicao_binaria = busca_binaria(dados_consumo, insumo_busca)

    print(f"\nResultado da Busca Sequencial para '{insumo_busca}': {posicao_sequencial}")
    print(f"Resultado da Busca Binária para '{insumo_busca}': {posicao_binaria}")
