from cliente import cadastrar_cliente,listar_clientes,editar_cliente,excluir_cliente
from conexao import conectar,usuario_e_senha

from produto import cadastrar_produto,listar_produtos,editar_produto,excluir_produto



def ler_opcao():
    print('\n=======infomais========\n')
    print('1 - cadastrar cliente')
    print('2 - listar clientes')
    print('3 - excluir cliente')
    print('4 - editar cliente')
    print('5 - cadastrar produto')
    print('6 - listar produtos')
    print('7 - editar preço')
    print('8 - excluir produto')
    print('0 - sair')

    return int(input("escolha uma opção: ").strip())


def menu(): 
    usuario,senha = usuario_e_senha()

    if usuario is False or senha is False:
        return
    
    
    while True:
        try:
            opc = ler_opcao()
            print()
            with conectar(usuario,senha) as conexao_crud:
                if opc == 1:
                    cadastrar_cliente(conexao_crud)

                elif opc == 2:
                    dados_cliente = listar_clientes(conexao_crud)
                    if dados_cliente is False:
                        continue
                    
                elif opc == 3:
                    excluir_cliente(conexao_crud)
                    
                elif opc == 4 :
                    editar_cliente(conexao_crud)
                    
                   

                elif opc == 5:
                    cadastrar_produto(conexao_crud)

                elif opc == 6:
                    listar_produtos(conexao_crud)

                elif opc == 7:
                    editar_produto(conexao_crud)

                    
                elif opc == 8:
                    excluir_produto(conexao_crud)


                elif opc == 0:
                    print('sucesso sistema encerado')
                    break        

                else:
                    print('opção invalida')

        except ValueError:
            print('valor invalido\ntente novamente\n')


if __name__ == '__main__':
    menu()