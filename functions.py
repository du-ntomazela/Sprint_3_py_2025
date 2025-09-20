import pandas as pd
import datetime as dt


def log_action(action, user):
    data = dt.now().strftime(r"%Y-%m-%d")
    try:
        logs_df = pd.read_excel(f'Base de Dados/logs_sistema_{data}.xlsx')
    except FileNotFoundError:
        logs_df = pd.DataFrame(columns=['timestamp', 'user', 'action'])
    
    new_log = {
        'timestamp': dt.datetime.now(),
        'user': user,
        'action': action
    }
    
    logs_df = logs_df.append(new_log, ignore_index=True)
    logs_df.to_excel(f'Base de Dados/logs_sistema_{data}.xlsx', index=False)

def escolha_lista(lista):
    for i, item in enumerate(lista, start=1):
        print(f"{i}. {item}")
    while True:
        try:
            escolha = input("Escolha uma opção pelo número: ")
            if escolha in lista:
                return escolha
            else:
                print("Número inválido. Tente novamente.")
        except Exception as e:
            print("Erro inesperado:", e)

def view_all_users():
    try:
        users_df = pd.read_excel('Base de Dados/base_de_dados_usuarios.xlsx')
        print("\n--- Lista de Usuários ---")
        print(users_df)
    except FileNotFoundError:
        print("Arquivo de usuários não encontrado.")
    except Exception as e:
        print(f"Erro ao ler o arquivo de usuários: {e}")

def add_new_user():
    try:
        users_df = pd.read_excel('Base de Dados/base_de_dados_usuarios.xlsx')
        
        new_user = {}
        
        new_user['nome_usuario'] = input("Digite o nome do novo usuário: ")
        new_user['email'] = input("Digite o email do novo usuário: ")
        new_user['senha'] = input("Digite a senha do novo usuário: ")
        new_user["permissao"] = escolha_lista(['Admin', 'User'])

        users_df.loc[len(users_df)] = new_user
        users_df.to_excel('Base de Dados/base_de_dados_usuarios.xlsx', index=False)
        
        print("Novo usuário adicionado com sucesso.")
    except FileNotFoundError:
        print("Arquivo de usuários não encontrado.")
    except Exception as e:
        print(f"Erro ao adicionar novo usuário: {e}")
    
def remove_user():
    try:
        users_df = pd.read_excel('Base de Dados/base_de_dados_usuarios.xlsx')
        
        print("\n--- Remover Usuário ---")
        print(users_df[['nome_usuario', 'email']])
        
        user_to_remove = input("Digite o nome do usuário a ser removido: ")
        
        if user_to_remove in users_df['nome_usuario'].values:
            users_df = users_df[users_df['nome_usuario'] != user_to_remove]
            users_df.to_excel('Base de Dados/base_de_dados_usuarios.xlsx', index=False)
            print(f"Usuário '{user_to_remove}' removido com sucesso.")
        else:
            print(f"Usuário '{user_to_remove}' não encontrado.")
    except FileNotFoundError:
        print("Arquivo de usuários não encontrado.")
    except Exception as e:
        print(f"Erro ao remover usuário: {e}")

