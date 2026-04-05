import sqlite3

conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor() # Serve como mensageiro entre o Python e o sqlite

cursor.execute("""CREATE TABLE IF NOT EXISTS contas_bancarias 
               (
                   id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
                   titular TEXT NOT NULL,
                   saldo FLOAT NOT NULL,
                   cpf TEXT NOT NULL UNIQUE 
               )
               """)

# cursor.execute("""INSERT INTO contas_bancarias
#                (titular, saldo, cpf) VALUES
#                ('Lan',7000, '43276598790')
#                """)

cursor.execute("""SELECT titular, saldo FROM contas_bancarias WHERE id = 1""")
cursor.execute("DELETE FROM contas_bancarias WHERE id = 1")
contas = cursor.fetchall() # pegará o resultado do comando acima e guardar o resultado em 'contas'
cursor.execute("""UPDATE contas_bancarias SET saldo = 5000 WHERE id = 2""")

for conta in contas:
    titular, saldo = conta
    print(f"""Titular: {titular}
Saldo: {saldo}
    """)
conexao.commit()
conexao.close()

