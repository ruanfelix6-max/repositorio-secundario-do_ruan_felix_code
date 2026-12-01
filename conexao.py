from getpass import getpass

import mysql.connector



def conectar(usuario,senha):
    return mysql.connector.connect(
        host = 'localhost',
        database = 'infomais',
        user = usuario,
        password = senha
    )



def usuario_e_senha():
    usuario = input('usuario sql: ')
    senha = getpass('senha sql: ')
        
    try:
        with conectar(usuario,senha):
            print('conexao realizada')

        return usuario,senha
        
    except mysql.connector.Error as erro:
        print(f'\nfalha na conexao {erro}\n')
        return False,False


