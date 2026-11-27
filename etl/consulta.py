from conexao import conectar_banco

conexao = conectar_banco()
cursor = conexao.cursor()

cursor.execute("SELECT * FROM indicadores_educacionais;")
resultados = cursor.fetchall()

print("📊 Dados na tabela indicadores_educacionais:")
for linha in resultados:
    print(linha)

cursor.close()
conexao.close()