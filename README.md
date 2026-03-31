# 🗃️ [SD] Servidor de Dados

> **CTeSP em Redes e Sistemas Informáticos** · ISTEC Porto · Ano letivo 2024/2025

---

## 📋 Informações da UC

| Campo | Detalhe |
|-------|---------|
| **Unidade Curricular** | Servidor de Dados |
| **Professor** | Sérgio Caldas |
| **Curso** | CTeSP — Redes e Sistemas Informáticos |
| **Período** | 3.º Semestre |
| **Ano** | 2.º Ano |
| **Ano letivo** | 2024 / 2025 |
| **Aluno** | Gonçalo Lopes Fernandes · Nº 2022148 |
| **Nota Final** | 12 — Doze valores |

---

## 📁 Estrutura do Repositório

```
.
├── exercicios/
│   ├── 14.10 . 11.png                                    # Screenshot SSMS — aula 14/10
│   ├── 14.10 1.png                                       # Screenshot SSMS — aula 14/10
│   ├── 14.10 2.png                                       # Screenshot SSMS — aula 14/10
│   ├── 14.10 3.png                                       # Screenshot SSMS — aula 14/10
│   ├── 14.10 4.png                                       # Screenshot SSMS — aula 14/10
│   ├── 14.10 5.png                                       # Screenshot SSMS — aula 14/10
│   ├── 14.10 6.png                                       # Screenshot SSMS — aula 14/10
│   ├── 14.10 7.png                                       # Screenshot SSMS — aula 14/10
│   ├── 14.10 8.png                                       # Screenshot SSMS — aula 14/10
│   ├── 14.10.2024 9.png                                  # Screenshot SSMS — aula 14/10
│   ├── Atribuir Permissões.png                           # Atribuição de permissões a logins
│   ├── Atribuir Server Roles.png                         # Atribuição de server roles
│   ├── Backups 2.png                                     # Segundo backup da database
│   ├── Consultando Tabelas.png                           # Consulta às tabelas criadas
│   ├── Consultar Tabelas.png                             # Verificação de dados nas tabelas
│   ├── Consultas.png                                     # Queries de consulta
│   ├── Criação da Store Procedure.png                    # Criação de stored procedure
│   ├── Criação das tabelas e atribuição de relacionamento....png  # Criação de tabelas com FK
│   ├── Criação tabela stock.png                          # Criação da tabela de stock
│   ├── DataBase etc.png                                  # Vista geral da database
│   ├── Database.png                                      # Estrutura da database no SSMS
│   ├── Detach.png                                        # Operação de detach da BD
│   ├── Exclusão dos logins.png                           # Exclusão de logins existentes
│   ├── Exclusão e Logins again.png                       # Recriação de logins
│   ├── Help Caixas.png                                   # Informação sobre tabela Caixas
│   ├── Login & Server Roles.png                          # Logins e respetivos server roles
│   ├── Login Istec.png                                   # Criação do login istec
│   ├── Logins .png                                       # Vista geral dos logins
│   ├── Logs e Triggers.png                               # Tabela de logs e triggers
│   ├── mdf e ldf.png                                     # Ficheiros .mdf e .ldf da BD
│   ├── Realização de Backups .png                        # Execução de backups
│   ├── Restore.png                                       # Operação de restore da BD
│   ├── RESTOREEE.png                                     # Verificação do restore
│   ├── Solution 14.10.2024.ssmssln                       # Ficheiro de solução SSMS
│   ├── SQLQuery1.sql                                     # Script SQL — logins, tabelas, roles, backups e linked server
│   ├── Tabela Adega created°.png                         # Confirmação da criação da tabela Adega
│   ├── Temp Caixas.png                                   # Tabela temporária #TempCaixas
│   ├── Teste Tabela Caixas.png                           # Teste da tabela Caixas
│   ├── Updates Deletes Verificações etc 2.png            # Operações DML e verificações (parte 2)
│   ├── Updates Deletes Verificações etc.png              # Operações DML e verificações
│   ├── Verificar utilizador Istec.png                    # Verificação do utilizador istec
│   ├── Verificação dos server roles.png                  # Verificação dos server roles atribuídos
│   ├── Verificar Restore.png                             # Confirmação do restore
│   ├── Verificar a existência da tabela Adega.png        # Verificação da tabela Adega
│   └── Verificar Backups feitos.png                      # Verificação dos backups realizados
├── material/
│   ├── Servidor de Dados/                                # Scripts Python para conexão à BD
│   │   ├── scratch.py                                    # Script Selenium (teste web scraping)
│   │   ├── SQL.py                                        # Conexão pyodbc ao SQL Server + listagem de drivers ODBC
│   │   ├── teste sql.py                                  # Teste de conexão pyodbc com try/except
│   │   └── teste.py                                      # Script Python de teste simples
│   ├── Servidor_de_Dados_GonçaloFernandes148_TiagoFigueiredo155.pdf  # Trabalho de grupo — relatório completo
│   └── Servidores de Dados - Gonçalo Fernandes2022148.pdf            # Trabalho individual — relatório completo
├── notas/
│   └── Pauta_SD_2RSI.pdf                                 # Pauta final da UC
└── README.md
```

---

## 📝 Trabalhos Realizados

### Trabalho de Grupo — Sistema de Gestão de Garrafeira

**Grupo:** Gonçalo Fernandes (Nº 2022148) e Tiago Figueiredo (Nº 2022155)

Desenvolvimento de um sistema completo de gestão para uma garrafeira em SQL Server, abordando:

- **Configuração inicial do ambiente SQL Server** — criação de logins (`istec`, `dbcreator_istec`, `dbcreator_Unknow`, `outro_Unknow`), atribuição de server roles (`sysadmin`, `dbcreator`, `public`) e configuração de permissões de segurança.
- **Modelagem e criação da base de dados `Garrafeira`** — criação das tabelas `Produtores` (com ID_Prod, Nome_vinho, Morada, Contacto, NIF), `Adega` (com Caixa, ID_Prod como FK, Nome_vinho, Ano, Numero_Garrafas, Classificacao, Cor_Tipo, Prazo, Estante) e `#TempCaixas` (tabela temporária).
- **Controle de permissões** — criação de database roles (`no_delete_role`), restrição de operações DELETE para utilizadores específicos e implementação/teste de permissões.
- **Stored procedures e triggers** — criação da procedure `InserirVinho` para inserção de registos na tabela Adega; implementação de triggers de auditoria (`trg_Insert_Adega`, `trg_Delete_Adega`, `trg_Update_Adega`) com registo na tabela `LogOperacoes`.
- **Backup, restore, detach e attach** — realização de backups da database para `C:\Backups\Garrafeira.bak`, verificação de backups com consulta ao `backupset`/`backupmediafamily`, operações de `sp_detach_db` e `RESTORE DATABASE` com `MOVE` e `REPLACE`.
- **Aplicação em Python** — instalação dos drivers Microsoft ODBC, conexão à base de dados via `pyodbc` (VS Code), teste de conexão e listagem de drivers ODBC instalados.

### Trabalho Individual — Sistema de Gestão de Garrafeira

**Aluno:** Gonçalo Fernandes (Nº 2022148)

Versão individual do mesmo projeto, com relatório detalhado cobrindo todas as etapas: configuração do ambiente, modelagem da BD, stored procedures, triggers, backups e integração com Python. Inclui secções adicionais sobre criação de schema e documentação da estrutura da base de dados.

### Exercícios Práticos em Aula

Screenshots e ficheiros das aulas práticas no SQL Server Management Studio (SSMS), incluindo: criação de logins e server roles, criação de tabelas com relacionamentos (FK), operações DML (INSERT, UPDATE, DELETE), stored procedures, triggers, backups/restore, detach/attach, verificação de ficheiros `.mdf`/`.ldf`, e um script SQL completo (`SQLQuery1.sql`) com criação de login `RSI`, database `TurmaRSI`, tabelas `Produtos` e `Log`, database roles, backup devices e linked servers.

---

## 📚 Temas Abordados na UC

| Tema | Descrição |
|------|-----------|
| SQL Server e SSMS | Instalação, configuração e utilização do SQL Server Management Studio |
| Logins e Server Roles | Criação de logins, atribuição de server roles (sysadmin, dbcreator, public) |
| Criação de Bases de Dados | CREATE DATABASE, USE, modelagem relacional |
| Tabelas e Relacionamentos | CREATE TABLE, PRIMARY KEY, FOREIGN KEY, tipos de dados |
| Database Roles e Permissões | CREATE ROLE, DENY, GRANT, controle de acesso granular |
| Stored Procedures | Criação de procedures para inserção de dados parametrizada |
| Triggers e Auditoria | Triggers AFTER INSERT/DELETE/UPDATE, tabela de log de operações |
| Backup e Restore | BACKUP DATABASE, RESTORE DATABASE, RESTORE FILELISTONLY |
| Detach e Attach | sp_detach_db, localização de ficheiros .mdf e .ldf |
| Linked Servers | sp_addlinkedserver, comunicação entre instâncias SQL Server |
| Python e pyodbc | Conexão ao SQL Server via Python com ODBC Driver 17/18 |
| Selenium | Introdução a web scraping com Selenium WebDriver |

---

## 📬 Contacto

**Gonçalo Fernandes** · [goncalo.fernandes.2022148@my.istec.pt](mailto:goncalo.fernandes.2022148@my.istec.pt)
