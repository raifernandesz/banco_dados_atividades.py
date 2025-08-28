import sqlite3

#Criamos a conexao com o banco e guardamos na variavel 'Banco#'
escola = sqlite3.connect('escola.db')


# Criamos a variavel cursor e colocamos em uma variavel
cursor = escola.cursor()

 # #Criando a tabela pessoas com os campos necessarios
# cursor.execute("CREATE TABLE alunos (id  integer,nome text,idade integer,nota integer , turma text)")


# # # Inserindo na tabela desejada os valores 
cursor.execute("INSERT INTO alunos VALUES(12,'Rai',17,10, 'B')")


# # # ENVIANDO OS DADOS 
escola.commit()


# # PRINTAR A INFORMAÇÃO
cursor.execute("SELECT * FROM alunos")
print(cursor.fetchall())