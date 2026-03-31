import pyodbc

# Defina os parâmetros de conexão
server = 'NINKEAR-LAPTOP-\SQLDEV'  # Nome ou endereço IP do seu servidor SQL
database = 'nome2'  # Nome da base de dados
username = 'sa'  # Nome de usuário para o SQL Server
password = '1234567'  # Senha para o SQL Server
driver = 'ODBC Driver 17 for SQL Server'  # Nome do driver ODBC (verifique se está instalado)

try:
    # Tente fazer a conexão
    connection = pyodbc.connect(
        f'DRIVER={driver};SERVER={server};DATABASE={database};UID={username};PWD={password}'
    )
    print("Conexão bem-sucedida!")
    connection.close()

except Exception as e:
    print("Erro ao conectar à base de dados:", e)
