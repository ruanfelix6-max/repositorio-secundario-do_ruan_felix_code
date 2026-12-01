from mysql.connector import Error


def cadastrar_cliente(conexao):
    while True :
        nome = input('nome: ').strip()
        email = input('email: ').strip()
        if not nome or not email:
            print('digite o nome e email')
            continue

        if len(nome) > 80 or len(email) > 120:
            print('nome ou email ultrapasa limite de caracteres')
            continue
        
        break
        
    sql = 'INSERT INTO cliente (nome,email) VALUES (%s,%s)'

    try:
        with conexao.cursor() as cursor:
            cursor.execute(sql,(nome,email)) 

            codigo = cursor.lastrowid

        conexao.commit()

    except Error as erro:
        print(f'\nfalha em inserir nome e email {erro}\n')
        conexao.rollback()
        return 
            

    print(f'cliente com id: {codigo} cadastrado com sucesso')



def listar_clientes(conexao):
    sql = 'SELECT * FROM cliente'
    with conexao.cursor() as cursor:
        cursor.execute(sql)
        registros = cursor.fetchall()
        if not registros:
            print('nenhum cliente cadastrado')
            return False

    for registro in registros:
        print(f'id cliente:{registro[0]} | nome cliente:{registro[1]} | email cliente:{registro[2]}\n')
    return True

def selecionar_cliente(conexao):
    try:
        id_cliente = int(input('digite o id do cliente: ').strip())
    except ValueError:
        print('\nvalor invalido! \ndigite um id com caracter inteiro exemplo 1,2,3,4,5\n')
        return False

    with conexao.cursor() as cursor:
        cursor.execute('SELECT * FROM cliente WHERE id_cliente = %s FOR UPDATE', (id_cliente,))
        
        cliente = cursor.fetchone()

        if cliente is None:
            print('\ncliente não encontrado verifique o id \n')
            return False
        
        return cliente

def editar_cliente(conexao):
    cliente_selecionado = selecionar_cliente(conexao)
    if not cliente_selecionado:
        return 
    id_cliente = cliente_selecionado[0]
    nome_cliente = cliente_selecionado[1]
    email_cliente = cliente_selecionado[2]
    print('enter mantem o valor atual.')

    while True:
        novo_nome = input(f'nome atual: {nome_cliente} | digite novo nome: \n').strip()
        if novo_nome == '':
            print('nenhuma alteração feita')
            return
        novo_email = input(f'email atual {email_cliente} | ')

        if novo_email == '':
            print('não e permitido email vazio')
            continue


        if (nome_cliente,email_cliente) == (novo_nome,novo_email):
            print('nome e email igual ao antigo por favor digite um novo nome para nome e email caso deseja sair clique enter')
            continue

        if len(nome_cliente) > 80 or len(email_cliente) > 120:
            print('novo nome ou novo email ultrapasa o limite de caracteres\no limite de caracteres no nome e 80 e o limite de caracteres no email e 120')
            continue

        break

    with conexao.cursor() as cursor:
        sql = 'UPDATE cliente SET nome = %s,email = %s WHERE id_cliente = %s'
        cursor.execute(sql,(novo_nome,novo_email,id_cliente))
    conexao.commit()




def excluir_cliente(conexao):
    cliente_selecionado = selecionar_cliente(conexao)
    if cliente_selecionado is False:
        return
    id_cliente = cliente_selecionado[0]
    nome_cliente = cliente_selecionado[1]
    email_cliente = cliente_selecionado[2]

    while True:
        print(f'voce tem certeza absoluta que quer excluir o cliente {nome_cliente} com id {id_cliente}')
        opc = input('digite s pra sim e n pra não').strip().lower()
        if opc == 's':
            break
        elif opc == 'n':
            print('exclusao encerada')
            return 
        else:
            print('opção invalida digite somente s e n')

    with conexao.cursor() as cursor:
        sql = 'DELETE FROM cliente WHERE id_cliente = %s '
        cursor.execute(sql,(id_cliente,))
    conexao.commit()
    
    print(f'cliente com id: {id_cliente} e com nome: {nome_cliente} junto ao email:{email_cliente} foi excluido com sucesso')

    




