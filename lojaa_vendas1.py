import sqlite3

#Criamos a conexao com o banco e guardamos na variavel 'Banco#'
loja = sqlite3.connect('loja.db')


# Criamos a variavel cursor e colocamos em uma variavel
cursor = loja.cursor()

 # #Criando a tabela funiconarios com os campos necessarios
# cursor.execute("CREATE TABLE vendas(id integer, produto text, quantidade integer, preco_unitario integer, cliente text)")


# # # Inserindo na tabela desejada os valores 
#cursor.execute("INSERT INTO vendas VALUES(8,'computador', 1, 1500, 'Joao')")


# # # ENVIANDO OS DADOS 
loja.commit()


# # PRINTAR A INFORMAÇÃO
cursor.execute("SELECT produto,cliente FROM vendas ")
print(cursor.fetchall())