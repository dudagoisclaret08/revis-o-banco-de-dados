#####🍔 2. Sistema de Restaurante


import sqlite3 

conexao = sqlite3.connect("restaurante.db")
cursor = conexao.cursor()

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS clientes (
#     id INTEGER PRIMARY KEY,
#     nome TEXT NOT NULL,
#     telefone INTEGER 
# )
# """)

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS pratos (
#     id INTEGER PRIMARY KEY,
#     nome TEXT NOT NULL,
#     preço INTEGER 
# )
# """)


# cursor.execute("""
# CREATE TABLE IF NOT EXISTS pedidos (
#     id INTEGER PRIMARY KEY,
#     id_clientes INTEGER NOT NULL,
#     dados TEXTO
# )
# """)

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS itens_pedido (
#     id INTEGER PRIMARY KEY,
#     id_pedido INTEGER NOT NULL,
#     id_prato INTEGER,
#     quantidade TEXTO            
# )
# """)


# conexao = sqlite3.connect('restaurante.db')
# cursor = conexao.cursor()

# cursor.execute("INSERT INTO clientes (id, nome, telefone) VALUES (1, 'Diogo', '333333')")
# cursor.execute("INSERT INTO clientes (id, nome, telefone) VALUES (2, 'Vinicius', '473438')")
# cursor.execute("INSERT INTO clientes (id, nome, telefone) VALUES (3, 'Vitor', '7847601')")
 

# conexao = sqlite3.connect('restaurante.db')
# cursor = conexao.cursor()

# cursor.execute("INSERT INTO pratos (id, nome, preço) VALUES (1, 'porçao de carne', '40')")
# cursor.execute("INSERT INTO pratos (id, nome, preço) VALUES (2, 'pastel', '10')")
# cursor.execute("INSERT INTO pratos (id, nome, preço) VALUES (3, ' porçao de batata', '20')")


# conexao = sqlite3.connect('restaurante.db')
# cursor = conexao.cursor()

# cursor.execute("INSERT INTO pedidos (id, id_clientes, dados) VALUES (1, 1, 'porção de carne')")
# cursor.execute("INSERT INTO pedidos (id, id_clientes, dados) VALUES (2, 2, 'pastel')")
# cursor.execute("INSERT INTO pedidos (id, id_clientes, dados) VALUES (3, 3, 'porção de batata')")


conexao = sqlite3.connect('restaurante.db')
cursor = conexao.cursor()

# cursor.execute("INSERT INTO itens_pedido (id, id_pedido, id_prato, quantidade) VALUES (1, 1, 1, 3)")
cursor.execute("INSERT INTO itens_pedido (id, id_pedido, id_prato, quantidade) VALUES (2, 2, 2, 2)")
cursor.execute("INSERT INTO itens_pedido (id, id_pedido, id_prato, quantidade) VALUES (3, 3, 3, 1)")


conexao.commit()
conexao.close()
