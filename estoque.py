from functions_estoque import *

def estoque_menu():
    while True:
        print("\n--- Menu de Estoque ---")
        print("1. Vizualizar estoque")
        print("2. Adicionar produto")
        print("3. Remover produto")
        print("4. Atualizar quantidade de produto")
        print("5. Ordenar e buscar consumo de insumos")
        print("6. Sair")
        
        choice = input("Escolha uma opção: ")
        
        if choice == '1':
            view_stock()
        elif choice == '2':
            add_product()
        elif choice == '3':
            remove_product()
        elif choice == '4':
            update_product_quantity()
        elif choice == '5':
            testar_busca_ordenacao()
        elif choice == '6':
            print("Saindo do menu de estoque.")
            sair(0)
            break
        else:
            print(" Opção inválida. Tente novamente.")
        

