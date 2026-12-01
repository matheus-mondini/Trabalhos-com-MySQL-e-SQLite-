import os 
os.system("cls")

import mysql.connector
from mysql.connector import Error

HOST = "localhost"
USER = "root" 
PASSWORD = "root" 
DATABASE = "" 

def config(banco):     # Usar essa funcao sempre no começo de um novo projeto
    global DATABASE    # Para apontar qual banco ela vai se conectar
    DATABASE = banco

def abrir_conexao():
    try:
        conexao = mysql.connector.connect(
            host= HOST,
            user= USER,
            password= PASSWORD,
            database=DATABASE)
        
        if conexao.is_connected():
            return conexao

    except Error as e:
        print(f"Erro: {e}")

def fechar_conexao(conexao,cursor):

    if conexao.is_connected:
        cursor.close()
        conexao.close()

def execute_non_query(sql):
    try:
        conexao = abrir_conexao()
        if conexao.is_connected():
            cursor = conexao.cursor()
            cursor.execute(sql) 
            conexao.commit()


    except Error as e:
        print(f"Erro na função nonquery: {e}")

    finally:
        fechar_conexao(conexao,cursor)

def execute_query(sql):
    try:
        conexao=abrir_conexao()
        if conexao.is_connected():
            cursor = conexao.cursor(dictionary=True) 
            cursor.execute(sql)
            dados = cursor.fetchall()
            return dados

    except Error as e:
        print(f"Erro na função query: {e}")
    finally:
        fechar_conexao(conexao,cursor)