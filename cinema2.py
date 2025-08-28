import sqlite3

#Criamos a conexao com o banco e guardamos na variavel 'Banco#'
cinema = sqlite3.connect('cinema.db')


# Criamos a variavel cursor e colocamos em uma variavel
cursor = cinema.cursor()

 # #Criando a tabela funiconarios com os campos necessarios
# cursor.execute("CREATE TABLE filmes(id, titulo, genero, ano, avaliacao)")


# # # Inserindo na tabela desejada os valores 
# cursor.execute("INSERT INTO filmes VALUES(10,'matrix','acao', 1999, 4)")


# # # ENVIANDO OS DADOS 
cinema.commit()


# # PRINTAR A INFORMAÇÃO
cursor.execute("SELECT  ano, avaliacao  From filmes where ano > 2010")
print(cursor.fetchall())