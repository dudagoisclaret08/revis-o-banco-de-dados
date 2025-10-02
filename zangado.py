import sqlite3

conexao = sqlite3.connect ('biblioteca.db')
cursor = conexao.cursor()

# cursor.execute("PRAGMA foreign_keys = ON")

cursor.execute("""
CREATE TABLE IF NOT EXISTS autores (
    id INTEGER PRIMARY KEY,
    nome TEXT NOT NULL,
    nacionalidade TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS livros (
    id INTEGER PRIMARY KEY,
    titulo TEXT NOT NULL,
    ano INTEGER,
    id_autor INTEGER,
    FOREIGN KEY (id_autor) REFERENCES autores(id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS emprestimos (
    id INTEGER PRIMARY KEY,
    id_livro INTEGER,
    nome_aluno TEXT,
    data_emprestimo DATE,
    data_devolucao DATE,
    FOREIGN KEY (id_livro) REFERENCES livros(id)
)
""")


# cursor.execute('INSERT INTO autores (nome, nacionalidade) VALUES  ("Machado de Assis", "Brasileiro")')
# cursor.execute('INSERT INTO livros (titulo, ano, id_autor) VALUES  ("Dom Casmurro", 1899, 1)')


# cursor.execute("INSERT INTO autores (nome, nacionalidade) VALUES (?, ?)", ('Clarice Lispector', 'Ucraniana'))
# id_autor = cursor.lastrowid
# cursor.execute("INSERT INTO livros (titulo, ano, id_autor) VALUES (?, ?, ?)", ('A Hora da Estrela', 1977, id_autor))


# cursor.execute("INSERT INTO autores (nome, nacionalidade) VALUES (?, ?)", ('Jorge Amado', 'Brasileiro'))
# id_autor = cursor.lastrowid
# cursor.execute("INSERT INTO livros (titulo, ano, id_autor) VALUES (?, ?, ?)", ('Capitães da Areia', 1937, id_autor))


# cursor.execute("INSERT INTO autores (nome, nacionalidade) VALUES (?, ?)", ('Isabel Allende', 'Chilena'))
# id_autor = cursor.lastrowid
# cursor.execute("INSERT INTO livros (titulo, ano, id_autor) VALUES (?, ?, ?)", ('A Casa dos Espíritos', 1982, id_autor))

# cursor.execute("INSERT INTO autores (nome, nacionalidade) VALUES (?, ?)", ('Gabriel García Márquez', 'Colombiano'))
# id_autor = cursor.lastrowid
# cursor.execute("INSERT INTO livros (titulo, ano, id_autor) VALUES (?, ?, ?)", ('Cem Anos de Solidão', 1967, id_autor))


# cursor.execute("INSERT INTO autores (nome, nacionalidade) VALUES (?, ?)", ('José Saramago', 'Português'))
# id_autor = cursor.lastrowid
# cursor.execute("INSERT INTO livros (titulo, ano, id_autor) VALUES (?, ?, ?)", ('Ensaio sobre a Cegueira', 1995, id_autor))


##### 3 - UPDATE: Atualizar a data de devolução de um livro
# 👉 COMPLETE:

cursor.execute(""" 
INSERT INTO emprestimos (id_livro, nome_aluno, data_emprestimo, data_devolucao)
VALUES (?, ?, ?, ?)
""", (1, 'João Silva', '2025-09-25', '2025-10-01'))  

# cursor.execute("""
# INSERT INTO emprestimos (id_livro, nome_aluno, data_emprestimo, data_devolucao)
# VALUES (?, ?, ?, ?)
# """, (2, 'Maria Oliveira', '2025-09-20', '2025-09-30'))

# cursor.execute("""
# INSERT INTO emprestimos (id_livro, nome_aluno, data_emprestimo, data_devolucao)
# VALUES (?, ?, ?, ?)
# """, (3, 'Carlos Santos', '2025-09-22', '2025-11-30'))  # Empréstimo ainda não devolvido

# cursor.execute("""
# INSERT INTO emprestimos (id_livro, nome_aluno, data_emprestimo, data_devolucao)
# VALUES (?, ?, ?, ?)
# """, (4, 'Ana Paula', '2025-09-23', '2025-10-05'))


# 4 - SELECT: Consultar os livros emprestados por um aluno
# 👉 COMPLETE:

cursor.execute("""
    SELECT livros.titulo, livros.ano
    FROM livros
    JOIN emprestimos ON livros.id = emprestimos.id_livro
    WHERE emprestimos.nome_aluno = ?
""", ("João Silva",))  # ou outro nome de aluno que você tiver inserido

print(cursor.fetchall())



# # 5 - DELETE: Remover um empréstimo concluído
# # 👉 COMPLETE:
# cursor.execute("DELETE FROM emprestimos WHERE id_livro = ?", (1,))  #### olhar o lugar da virgula 

###### faz rodar 
conexao.commit()
conexao.close()








