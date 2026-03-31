CREATE LOGIN [RSI]
WITH PASSWORD = 'Fernandes1@';

ALTER SERVER ROLE dbcreator ADD MEMBER [RSI];

CREATE DATABASE TurmaRSI;

USE TurmaRSI;
CREATE USER [RSI] FOR LOGIN [RSI];

USE TurmaRSI;

CREATE TABLE Produtos (
	Id INT PRIMARY KEY,
	Marca NVARCHAR (100),
	Quantidade INT,
	ValorUnidade DECIMAL (10,2),
	T CHAR (1)
);

CREATE TABLE Log (
	Id INT PRIMARY KEY,
	Operação NVARCHAR (50),
	Data DATETIME DEFAULT GETDATE ()
);

USE TurmaRSI;
CREATE ROLE NoDeleteRole;

DENY DELETE ON SHEMA::dbo TO NoDeleteRole;

EXEC sp_addrolemember 'NoDeleteRole', 'RSI';

USE master;
EXEC sp_addumpdevice 'disk', 'Backup_RSI', 'C:\Backups\Backup_RSI.bak', 'X:\Backups\Backup_RSI.bak';

EXEC sp_addlinkedserver
	@server = 'LINK_SERVER',
	@srvproduct = ' ',
	@provider = 'SQLNCLI',
	@datasrc = 'RSI';






