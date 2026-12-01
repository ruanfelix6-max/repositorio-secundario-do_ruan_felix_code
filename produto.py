from mysql.connector import Error

def cadastrar_produto(conexao):
    while True :
        nome_produto = input('nome do produto: ').strip()
        if not nome_produto or len(nome_produto) > 80:
            print('nome invalido ou quantidade de caracteres maior que 80')
            continue
        try:
            preco_atual = float(input('digite o preço do produto: ').strip())

        except ValueError:
            print('preço invalido')
            continue
        break

       
        
    sql = 'INSERT INTO produto (nome,preco_atual) VALUES (%s,%s)'

    try:
        with conexao.cursor() as cursor:
            cursor.execute(sql,(nome_produto,preco_atual)) 

            codigo = cursor.lastrowid

        conexao.commit()

    except Error as erro:
        print(f'\nfalha em inserir produto {erro}\n')
        conexao.rollback()
        return 
            

    print(f'produto com id: {codigo} cadastrado com sucesso')



def listar_produtos(conexao):
    sql = 'SELECT * FROM produto'
    with conexao.cursor() as cursor:
        cursor.execute(sql)
        registros = cursor.fetchall()
        if not registros:
            print('nenhum cliente cadastrado')
            return False
        
    for registro in registros:
        print(f'id produto:{registro[0]} | nome produto:{registro[1]} | preço produto:{registro[2]}\n')


def selecionar_produto(conexao):
    try:
        id_produto = int(input('digite o id do produto: ').strip())
    except ValueError:
        print('\nvalor invalido! \ndigite um id com caracter inteiro exemplo 1,2,3,4,5\n')
        return False

    with conexao.cursor() as cursor:
        cursor.execute('SELECT id_produto,preco_atual FROM produto WHERE id_produto = %s FOR UPDATE', (id_produto,))
        
        produto = cursor.fetchone()

        if produto is None:
            print('\nproduto não encontrado verifique o id \n')
            return False
        
        return produto


def editar_produto(conexao):
    produto_selecionado = selecionar_produto(conexao)
    if not produto_selecionado:
        return 
    id_produto = produto_selecionado[0]
    preco_atual =  produto_selecionado[1]

    while True:
        try:
            novo_preco = float(input(f'produto com id: {id_produto} | proço atual: {preco_atual} | digite o novo preço:\n'))
            if novo_preco < 0 :
                print('preço negativo digite um preço positivo')
                continue
            break
        except ValueError:
            print('erro de valor')
            return
        

    with conexao.cursor() as cursor:
        sql = 'UPDATE produto SET preco_atual = %s WHERE id_produto = %s'
        cursor.execute(sql,(novo_preco,id_produto))
    conexao.commit()




def excluir_produto(conexao):
    produto_selecionado = selecionar_produto(conexao)
    if produto_selecionado is False:
        return
    id_produto = produto_selecionado[0]

    while True:
        print(f'voce tem certeza absoluta que quer excluir o produto com id {id_produto}')
        opc = input('digite s pra sim e n pra não').strip().lower()
        if opc == 's':
            break
        elif opc == 'n':
            print('exclusao encerada')
            return 
        else:
            print('opção invalida digite somente s e n')
    

    with conexao.cursor() as cursor:
        sql = 'DELETE FROM produto WHERE id_produto = %s '
        cursor.execute(sql,(id_produto,))
    conexao.commit()
    
    print(f'produto com id:{id_produto} foi excluido com sucesso')