from administration import admin_menu
from estoque import estoque_menu

def main_menu():
    while True:
        print("\n--- Menu Principal ---")
        print("1. Menu de Estoque")
        print("2. Menu de Administração")
        print("3. Sair")
        
        choice = input("Escolha uma opção: ")
        
        if choice == '1':
            estoque_menu()
        elif choice == '2':
            admin_menu()
        elif choice == '3':
            print("Saindo do sistema.")
            break
        else:
            print(" Opção inválida. Tente novamente.")



main_menu()

