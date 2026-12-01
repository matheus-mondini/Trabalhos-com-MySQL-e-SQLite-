import time
import databaseMySql as MySQL
import databaseSqlite as SQLite
import os, time

os.system("color 6")

MySQL.config("seguradora")
SQLite.config(r"E:\MatheusMondini\BackEnd\ativs\AtivSeguro\seguradora.db")

global opcaodb
opcaodb = 0

def menu():
    os.system("cls")
    print("-- Seguradora Amassa Tudo Seguros --")
    print("Escolha uma opção:")
    print("1 - Cadastrar Cliente e Veículo")
    print("2- Listar Clientes Cadastrados")
    print("3- Registrar Sinistro")
    print("4- Listar Sinistros Registrados")
    print("5- Atualizar Status do Sinistro")
    print("6- Deletar Cliente")
    print("7- Sair")

def criar_tabela_mysql():
    sql = ""
    sql ="""CREATE TABLE IF NOT EXISTS CLIENTES(
    ID INT PRIMARY KEY AUTO_INCREMENT,
    NOME VARCHAR(255),
    CPF VARCHAR(11),
    MODELO_CARRO VARCHAR(255),
    PLACA_CARRO VARCHAR(7),
    VALOR_FRANQUIA FLOAT(10,2)
    );"""

    MySQL.execute_non_query(sql)

    sql = """CREATE TABLE IF NOT EXISTS SINISTROS(
    ID INT PRIMARY KEY AUTO_INCREMENT,
    ID_CLIENTE INT,
    DESCRICAO VARCHAR(255),
    DATA_OCORRENCIA DATE,
    VALOR_PREJUIZO DECIMAL(10,2),
    STATUS VARCHAR(20) DEFAULT 'Em Análise',
    FOREIGN KEY (ID_CLIENTE) REFERENCES CLIENTES(ID)
    ); """

    MySQL.execute_non_query(sql)

def criar_tabela_sqlite():
    sql = ""
    sql ="""CREATE TABLE IF NOT EXISTS CLIENTES(
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    NOME VARCHAR(255),
    CPF VARCHAR(11),
    MODELO_CARRO VARCHAR(255),
    PLACA_CARRO VARCHAR(7),
    VALOR_FRANQUIA REAL
    );"""

    SQLite.execute_non_query(sql)

    sql = """CREATE TABLE IF NOT EXISTS SINISTROS(
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    ID_CLIENTE INTEGER,
    DESCRICAO VARCHAR(255),
    DATA_OCORRENCIA DATE,
    VALOR_PREJUIZO REAL,
    STATUS VARCHAR(20) DEFAULT 'Em Análise',
    FOREIGN KEY (ID_CLIENTE) REFERENCES CLIENTES(ID)
    ); """

    SQLite.execute_non_query(sql)

def versaoSQL():
    global opcaodb
    print("Seguradora Amassa Tudo Seguros")
    print("Escolha qual versão do SQL deseja utilizar:")
    print("1 - MySQL")
    print("2 - SQLite")
    opcaodb = 0
    while opcaodb not in [1, 2]:
        opcaodb = int(input("Digite a opção desejada: "))
        if opcaodb == 1:
            print("Você escolheu MySQL")
            MySQL.config("seguradora")
            criar_tabela_mysql()
        elif opcaodb == 2:
            print("Você escolheu SQLite")
            SQLite.config("seguradora.db")
            criar_tabela_sqlite()
        else:
            print("Opção inválida. Por favor, escolha 1 ou 2.")
            versaoSQL()
    time.sleep(1)

def cadastrar_cliente():
    print("--- CADASTRAR CLIENTE ---")
    nome = input("Digite o nome do cliente: ").title()
    cpf = input("Digite o CPF do cliente (somente números): ")
    modelo_carro = input("Digite o modelo do carro: ").title()
    placa_carro = input("Digite a placa do carro: ").upper()
    valor_franquia = float(input("Digite o valor da franquia em R$: "))

    if opcaodb == 1:
        sql = f"INSERT INTO CLIENTES (NOME, CPF, MODELO_CARRO, PLACA_CARRO, VALOR_FRANQUIA) VALUES ('{nome}', '{cpf}', '{modelo_carro}', '{placa_carro}', {valor_franquia});"
        MySQL.execute_non_query(sql)
    elif opcaodb == 2:
        sql = f"INSERT INTO CLIENTES (NOME, CPF, MODELO_CARRO, PLACA_CARRO, VALOR_FRANQUIA) VALUES ('{nome}', '{cpf}', '{modelo_carro}', '{placa_carro}', {valor_franquia});"
        SQLite.execute_non_query(sql)

    print("Cliente cadastrado com sucesso!")
    coninuar = input("Aperte Enter para continuar")

def listar_clientes():
    print("--- LISTAR CLIENTES ---")
    if opcaodb == 1:
        sql = "SELECT * FROM CLIENTES;"
        clientes = MySQL.execute_query(sql)
        if not clientes:
            print("Sem clientes cadastrados")
        else:
            for i in clientes:
                print(f"""
ID: {i['ID']}|Nome: {i['NOME']}|CPF: {i['CPF']}|Modelo do Carro: {i['MODELO_CARRO']}|Placa do Carro: {i['PLACA_CARRO']}|Valor da Franquia: {i['VALOR_FRANQUIA']}""")
    elif opcaodb == 2:
        sql = "SELECT * FROM CLIENTES;"
        clientes = SQLite.execute_query(sql)
        if not clientes:
            print("Sem clientes cadastrados")
        else:
            for i in clientes:
                print(f"""
ID: {i['ID']}|Nome: {i['NOME']}|CPF: {i['CPF']}|Modelo do Carro: {i['MODELO_CARRO']}|Placa do Carro: {i['PLACA_CARRO']}|Valor da Franquia: {i['VALOR_FRANQUIA']}""")
    continuar = input("Aperte Enter para continuar")
    os.system("cls")

def registrar_sinistro():
    print("--- REGISTRAR SINISTRO ---")
    if opcaodb == 1:
        sql = "SELECT * FROM CLIENTES;"
        clientes = MySQL.execute_query(sql)
        if not clientes:
            print("Sem clientes cadastrados")
        else:
            for i in clientes:
                print(f"""
ID: {i['ID']}|Nome: {i['NOME']}|Modelo do Carro: {i['MODELO_CARRO']}|Placa do Carro: {i['PLACA_CARRO']}|Valor da Franquia: {i['VALOR_FRANQUIA']}""")
    elif opcaodb == 2:
        sql = "SELECT * FROM CLIENTES;"
        clientes = SQLite.execute_query(sql)
        if not clientes:
            print("Sem clientes cadastrados")
        else:
            for i in clientes:
                print(f"""
ID: {i['ID']}|Nome: {i['NOME']}|Modelo do Carro: {i['MODELO_CARRO']}|Placa do Carro: {i['PLACA_CARRO']}|Valor da Franquia: {i['VALOR_FRANQUIA']}""")
    id_cliente = int(input("Digite o ID do cliente: "))
    descricao = input("Digite a descrição do sinistro: ")
    data_ocorrencia = input("Digite a data da ocorrência (YYYY-MM-DD): ")
    valor_prejuizo = float(input("Digite o valor do prejuízo: "))

    if opcaodb == 1:
        sql = f"INSERT INTO SINISTROS (ID_CLIENTE, DESCRICAO, DATA_OCORRENCIA, VALOR_PREJUIZO) VALUES ({id_cliente}, '{descricao}', '{data_ocorrencia}', {valor_prejuizo});"
        MySQL.execute_non_query(sql)
        sql = f"SELECT VALOR_FRANQUIA FROM CLIENTES WHERE ID = {id_cliente};"
        MySQL.execute_query(sql)
    elif opcaodb == 2:
        sql = f"INSERT INTO SINISTROS (ID_CLIENTE, DESCRICAO, DATA_OCORRENCIA, VALOR_PREJUIZO) VALUES ({id_cliente}, '{descricao}', '{data_ocorrencia}', {valor_prejuizo});"
        SQLite.execute_non_query(sql)
        sql = f"SELECT VALOR_FRANQUIA FROM CLIENTES WHERE ID = {id_cliente};"
        SQLite.execute_query(sql)

    print("Sinistro registrado com sucesso!")

    print("ATENÇÃO!!!")
    if opcaodb == 1 and valor_prejuizo <= MySQL.execute_query(sql)[0]['VALOR_FRANQUIA']:
        sql = f"SELECT VALOR_FRANQUIA FROM CLIENTES WHERE ID = {id_cliente};"
        if valor_prejuizo <= MySQL.execute_query(sql)[0]['VALOR_FRANQUIA']:
            print("Não compensa acionar o seguro, pois o conserto é mais barato que a franquia.")
    elif opcaodb == 2 and valor_prejuizo <= SQLite.execute_query(sql)[0]['VALOR_FRANQUIA']:
        sql = f"SELECT VALOR_FRANQUIA FROM CLIENTES WHERE ID = {id_cliente};"
        if valor_prejuizo <= SQLite.execute_query(sql)[0]['VALOR_FRANQUIA']:
            print("Não compensa acionar o seguro, pois o conserto é mais barato que a franquia.")
    else:
        if opcaodb == 1:
            print(f"""
Prejuízo maior que a franquia, compensa acionar o seguro. 
Prejuízo de {valor_prejuizo}
Cliente pagará a franquia de R$ {MySQL.execute_query(sql)[0]['VALOR_FRANQUIA']}
Seguradora pagará {(valor_prejuizo - MySQL.execute_query(sql)[0]['VALOR_FRANQUIA'])}.""")
        elif opcaodb == 2:
            print(f"""
Prejuízo maior que a franquia, compensa acionar o seguro. 
Prejuízo de {valor_prejuizo}
Cliente pagará a franquia de R$ {SQLite.execute_query(sql)[0]['VALOR_FRANQUIA']}
Seguradora pagará {(valor_prejuizo - SQLite.execute_query(sql)[0]['VALOR_FRANQUIA'])}.""")
    continuar = input("Aperte Enter para continuar")
    os.system("cls")

def listar_sinistros():
    print("--- LISTAR SINISTROS ---")
    if opcaodb == 1:
        sql = """ 
SELECT sinistros.*, clientes.NOME, clientes.PLACA_CARRO FROM 
sinistros LEFT JOIN clientes ON sinistros.ID = clientes.ID;"""
        sinistros = MySQL.execute_query(sql)
        if not sinistros:
            print("Sem sinistros cadastrados")
        else:
            for i in sinistros:
                print(f"""
Nome do Cliente: {i['NOME']}|Placa do Carro: {i['PLACA_CARRO']}|Descrição do Sinistro: {i['DESCRICAO']}|Status do seguro: {i['STATUS']}""")

    elif opcaodb == 2:
        sql = """
SELECT sinistros.*, clientes.NOME, clientes.PLACA_CARRO FROM 
sinistros LEFT JOIN clientes ON sinistros.ID = clientes.ID;
"""
        sinistros = SQLite.execute_query(sql)
        if not sinistros:
            print("Sem sinistros cadastrados")
        else:
            for i in sinistros:
                print(f"""
ID: {i['ID']}|Nome do Cliente: {i['NOME']}|Placa do Carro: {i['PLACA_CARRO']}|Status do seguro: {i['STATUS']}""")
    continuar = input("Aperte Enter para continuar")
    os.system("cls")
            
def atualizar_status_sinistro():
    print("--- ATUALIZAR STATUS DO SINISTRO ---")
    if opcaodb == 1:
        sql = """SELECT sinistros.*, clientes.NOME, clientes.PLACA_CARRO, clientes.VALOR_FRANQUIA FROM 
                sinistros LEFT JOIN clientes ON sinistros.ID = clientes.ID;
                """
        clientes = MySQL.execute_query(sql)
        for i in clientes:
            print(f"""
ID: {i['ID']}|Nome: {i['NOME']}, ({i['PLACA_CARRO']})|Descrição do Sinistro: {i['DESCRICAO']}|Valor da Franquia: {i['VALOR_FRANQUIA']}|Status do seguro: {i['STATUS']}
""")
    elif opcaodb == 2:
        sql = """SELECT sinistros.*, clientes.NOME, clientes.PLACA_CARRO, clientes.VALOR_FRANQUIA FROM 
                sinistros LEFT JOIN clientes ON sinistros.ID = clientes.ID;
                """
        clientes = SQLite.execute_query(sql)
        for i in clientes:
            print(f"""
ID: {i['ID']}|Nome: {i['NOME']}, ({i['PLACA_CARRO']})|Descrição do Sinistro: {i['DESCRICAO']}|Status do seguro: {i['STATUS']}|Valor da Franquia: {i['VALOR_FRANQUIA']}
""")
    id_sinistro = int(input("Digite o ID do sinistro: "))
    novo_status = input("Digite o novo status (Em Análise, Aprovado, Rejeitado): ").title()

    if opcaodb == 1:
        sql = f"UPDATE SINISTROS SET STATUS = '{novo_status}' WHERE ID = {id_sinistro};"
        MySQL.execute_non_query(sql)
    elif opcaodb == 2:
        sql = f"UPDATE SINISTROS SET STATUS = '{novo_status}' WHERE ID = {id_sinistro};"
        SQLite.execute_non_query(sql)

    print("Status do sinistro atualizado com sucesso!")
    continuar = input("Aperte Enter para continuar")
    os.system("cls")

def deletar_cliente():
    print("--- DELETAR CLIENTE ---")
    if opcaodb == 1:
        sql = "SELECT * FROM CLIENTES;"
        clientes = MySQL.execute_query(sql)
        for i in clientes:
            print(f"""
ID: {i['ID']}, 
Nome: {i['NOME']}, 
CPF: {i['CPF']}, 
Modelo do Carro: {i['MODELO_CARRO']}, 
Placa do Carro: {i['PLACA_CARRO']}, 
Valor da Franquia: {i['VALOR_FRANQUIA']}""")
    elif opcaodb == 2:
        sql = "SELECT * FROM CLIENTES;"
        clientes = SQLite.execute_query(sql)
        for i in clientes:
            print(f"""
ID: {i['ID']}, 
Nome: {i['NOME']}, 
CPF: {i['CPF']}, 
Modelo do Carro: {i['MODELO_CARRO']}, 
Placa do Carro: {i['PLACA_CARRO']}, 
Valor da Franquia: {i['VALOR_FRANQUIA']}""")
    id_cliente = int(input("Digite o ID do cliente a ser deletado: "))

    if opcaodb == 1:
        sql = f"DELETE FROM CLIENTES WHERE ID = {id_cliente};"
        MySQL.execute_non_query(sql)
    elif opcaodb == 2:
        sql = f"DELETE FROM CLIENTES WHERE ID = {id_cliente};"
        SQLite.execute_non_query(sql)

    print("Cliente deletado com sucesso!")
    continuar = input("Aperte Enter para continuar")
    os.system("cls")
