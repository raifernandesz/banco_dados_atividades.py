import sqlite3

#Criamos a conexao com o banco e guardamos na variavel 'Banco#'
empresa = sqlite3.connect('empresa.db')


# Criamos a variavel cursor e colocamos em uma variavel
cursor = empresa.cursor()

 # #Criando a tabela funiconarios com os campos necessarios
# cursor.execute("CREATE TABLE funcionarios(id integer,nome text, cargo text, salario integer, departamento text)")


# # # Inserindo na tabela desejada os valores 
cursor.execute("INSERT INTO funcionarios VALUES(13, 'Raiane', 'gerente de contas', 20000 , 'presidente' )")


# # # ENVIANDO OS DADOS 
empresa.commit()


# # PRINTAR A INFORMAÇÃO
cursor.execute("SELECT * FROM funcionarios")
print(cursor.fetchall())