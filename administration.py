from functions import *

def admin_menu():
    while True:
        print("\n--- Admin Menu ---")
        print("1. Vizualizar todos usuários")
        print("2. Adicionar novo usuário")
        print("3. Remover usuário")
        print("4. Ver logs do sistema")
        print("5. Sair")
        
        choice = input("Escolha uma opção: ")
        
        if choice == '1':
            view_all_users()
        elif choice == '2':
            add_new_user()
        elif choice == '3':
            remove_user()
        elif choice == '4':
            print("Saindo do menu de administração.")
            break
        else:
            print(" Opção inválida. Tente novamente.")

