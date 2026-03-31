import pyodbc

# Exemplo de conexão com um banco de dados SQL Server
conn = pyodbc.connect('DRIVER={ODBC Driver 17 for SQL Server};'
                      'SERVER=NINKEAR-LAPTOP-\SQLDEV;'
                      'DATABASE=nome2;'
                      'UID=sa;'
                      'PWD=1234567')

# Listando todos os drivers ODBC disponíveis
drivers = pyodbc.drivers()
print("Drivers ODBC instalados:")
for driver in drivers:
    print(driver)
