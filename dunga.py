import sqlite3 

conexao = sqlite3.connect("escola.db")
cursor = conexao.cursor()


# cursor.execute("""
# CREATE TABLE IF NOT EXISTS alunos (
#     id INTEGER PRIMARY KEY,
#     nome TEXT NOT NULL,
#     idade INTEGER,
#     turma TEXT           
# )
# """)

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS disciplinas (
#     id INTEGER PRIMARY KEY,
#     nome TEXT NOT NULL,
#     carga_horaria INTEGER
# )
# """)

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS matriculas (
#     id INTEGER PRIMARY KEY,
#     id_aluno INTEGER,
#     id_disciplina INTEGER,
#     nota INTEGER           
# )
# """)


# cursor.execute("INSERT INTO alunos (id, nome, idade, turma) VALUES (1, 'João', 12, '3A')")
# cursor.execute("INSERT INTO alunos (id, nome, idade, turma) VALUES (2, 'Maria', 13, '1B')")
# cursor.execute("INSERT INTO alunos (id, nome, idade, turma) VALUES (3, 'Lucas', 14, '2º Ano C')")


# cursor.execute("INSERT INTO disciplinas (id, nome, carga_horaria) VALUES (?, ?, ?)", (1, 'matematica', 50))
# cursor.execute("INSERT INTO disciplinas (id, nome, carga_horaria) VALUES (?, ?, ?)", (2, 'portugues', 40))
# cursor.execute("INSERT INTO disciplinas (id, nome, carga_horaria) VALUES (?, ?, ?)", (3, 'historia', 30))


conexao.commit()
conexao.close()