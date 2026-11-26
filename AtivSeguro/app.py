import seguro as app

app.versaoSQL()

opcao = 0
while opcao != 7:
    app.menu()
    opcao = int(input("Digite a opção escolhida: "))
    if opcao == 1:
        app.cadastrar_cliente()
    elif opcao == 2:
        app.listar_clientes()
    elif opcao == 3:
        app.registrar_sinistro()
    elif opcao == 4:
        app.listar_sinistros()
    elif opcao == 5:
        app.atualizar_status_sinistro()
    elif opcao == 6:
        app.deletar_cliente()
    elif opcao == 7:
        print("Saindo do Sistema")
    else:
        print("Opção Inválida!")