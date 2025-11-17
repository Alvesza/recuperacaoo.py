import sqlite3 as sql
import flet as ft 

def main (page:ft.Page):
    page .title= "sistema de cadrasto " 
    def click (e):
        banco=sql.connect('cadrasto.db')
        cursor=banco.cursor()
        cursor.execute ("CREATE TABLE if not exists cadastro ( nome TEXT ,email TEXT,cpf insert,telefone insert)")
        nome1= nome.value
        # page.open(ft.SnackBar(ft.Text("Banco Criado",color="White"),bgcolor="Green"))
        if nome.value =="":
            page.open(ft.SnackBar(ft.Text("falta o nome",color="White"),bgcolor="red"))
        elif email.value == "":
             page.open(ft.SnackBar(ft.Text("termine de colocar o email ",color="White"),bgcolor="red"))
        elif email.value == "":
            page.open(ft.SnackBar(ft.Text("termine de colocar telefone",color="White"),bgcolor="red"))
        elif cpf.value == "":
            page.open(ft.SnackBar(ft.Text("termine de colocar o cpf ",color="White"),bgcolor="red"))
        else:
            page.open(ft.SnackBar(ft.Text("Cadastrado ! ",color="White"),bgcolor="GREEN"))
    nome = ft.TextField(label="Nome:",width=200)
    email = ft.TextField(label="email:",width=200)
    cpf = ft.TextField(label="cpf:",width=200)
    telefone = ft.TextField(label="telefone:",width=200)
    confirmar = ft.ElevatedButton("cadastrar",width=200,bgcolor="green",color="white",on_click=click)
    page.add(nome,email,cpf,telefone,confirmar)
    

ft.app(target=main)