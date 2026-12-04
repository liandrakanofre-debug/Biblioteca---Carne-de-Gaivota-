
#Sistema de Gestão de Biblioteca
#Liandra & Maria Eduarda

#Liandra e Maria Eduarda: Sistema de Gestão de Biblioteca - Cadastro de livros,
#empréstimos, multas, média de empréstimo(p/ semana) e gráficos de categorias;
import pandas as pd
import matplotlib.pyplot as plt
import sqlite3

def conectar():
  conexao = sqlite3.connect("carnedegaivota.db")
  conexao.execute("PRAGMA foreign_keys = ON")
  return conexao

def criar_tabelas():
  conexao = conectar()
  cursor = conexao.cursor()
  cursor.executescript("""
  CREATE TABLE IF NOT EXISTS livros (
      id_livro INTEGER PRIMARY KEY AUTOINCREMENT,
      titulo VARCHAR(50) NOT NULL UNIQUE,
      autor VARCHAR(30) NOT NULL,
      genero VARCHAR(30) NOT NULL,
      status INTEGER NOT NULL CHECK (status IN (0, 1)),
      quantidade INTEGER NOT NULL
  );

  CREATE TABLE IF NOT EXISTS  funcionarios (
    id_funcionario INTEGER PRIMARY KEY AUTOINCREMENT,
    nome_funcionario VARCHAR(50) NOT NULL,
    assistencias INTEGER NOT NULL,
    data_entrada DATE NOT NULL
  );

  CREATE TABLE IF NOT EXISTS emprestimos (
      id_emprestimo INTEGER PRIMARY KEY AUTOINCREMENT,
      id_livro INTEGER NOT NULL,
      id_funcionario INTEGER NOT NULL,
      data_emprestimo DATE NOT NULL,
      data_devolucao DATE NOT NULL,
      FOREIGN KEY (id_livro) REFERENCES livros(id_livro),
      FOREIGN KEY (id_funcionario) REFERENCES funcionarios(id_funcionario)
  );
  """)
  conexao.commit()
  conexao.close()

def insert_bd_inicial():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT COUNT(*) FROM funcionarios")
    if cursor.fetchone()[0] == 0:
        cursor.executemany(
            "INSERT INTO funcionarios (nome_funcionario, assistencias, data_entrada) VALUES (?, ?, ?)",
            [
                ("Cintia", 3, "2024-02-15"),
                ("Tiago", 7, "2015-06-28"),
                ("Silvia", 2, "2025-08-02"),
                ("Cillyane", 9, "2024-06-15"),
                ("Liandra", 3, "2015-06-08"),
                ("Emanuele", 10, "2025-05-22")
            ]
        )

    cursor.execute("SELECT COUNT(*) FROM livros")
    if cursor.fetchone()[0] == 0:
        cursor.executemany(
            "INSERT INTO livros (titulo, autor, genero, status, quantidade) VALUES (?, ?, ?, ?, ?)",
            [
                ("Verity", "Colleen Hoover", "Suspense", 1, 6),
                ("A Ultima Carta", "Rebecca Yarros", "Romance", 0, 20),
                ("Harry Potter: O Calice de fogo", "J. K. Rowling", "Fantasia", 0, 3),
                ("Jantar Secreto", "Raphael Montes", "Suspense", 0, 10),
                ("A Culpa é das Estrelas", "John Green","Romance", 1, 16),
                ("Suicidas", "Raphael Montes", "Suspense", 1, 19),
                ("A Corte de Espinho e Rosas", "Sarah J. Maas", "Fantasia", 0, 5),
                ("A Empregada", "Freida McFadden", "Suspense", 1, 2),
                ("Cronicas de Narnia", "C. S. Lewis", "Fantasia", 1, 13),
                ("Senhor dos Anéis", "J. R. R. Tolkien", "Fantasia", 1, 18)
            ]
        )

    cursor.execute("SELECT COUNT(*) FROM emprestimos")
    if cursor.fetchone()[0] == 0:
        cursor.executemany(
            "INSERT INTO emprestimos (id_livro, id_funcionario, data_emprestimo, data_devolucao) VALUES (?, ?, ?, ?)",
            [
                (8, 3, "2026-12-03", "2026-12-18"),
                (9, 1, "2026-07-03", "2026-07-18"),
                (6, 2, "2023-08-03", "2023-08-18"),
                (7, 2, "2025-05-03", "2025-05-18")
            ]
        )

    conexao.commit()
    conexao.close()

def menu():

  print("\n === Biblioteca Carne de Gaivota ===")
  print("Digite um número correspondente à função: ")
  print("1.Cadastrar novo livro")#INSERT
  print("2.Registrar novo empréstimo")#INSERT
  print("3.Acessar tabela de empréstimos")#SELECT
  print("4.Acessar tabela de funcionários") #ORDER BY para definir os mais antigos e mais novos
  print("5.Acessar tabela de livros cadastrados")#SELECT
  print("6.Consultar gráfico de empréstimos por gênero literário")#GRAFICO
  print("7.Consultar gráfico de empréstimos por dia")#GRAFICO
  print("8.Atualizar a quantidade de um livro")#UPDATE
  print("9.Deletar um livro da biblioteca")#DELETE
  print("10.Consultar livros por gênero literário")#WHERE com LIKE (para consultar com string)
  print("11.Consultar livros por quantidade")#WHERE
  print("12.Consultar funcionarios relacionados a emprestimos")#INNER JOIN para fazer consulta de funcionarios relacionados a emprestimos
  print("13.Consultar a média de livros por gênero")#AVG
  print("14.Consultar a soma total de livros cadastrados")#SUM
  print("15.Consultar liv9ros de menor e maior quantidade")#MIN e MAX
  print("16.Encerrar")


  escolha = int(input("Digite um número: "))
  return escolha

def cadastro_livros():
  print("== CADASTRAR NOVO LIVRO == ")
  titulo = str(input("Digite o nome do novo livro: "))
  autor = str(input("Digite o nome do autor: "))
  genero = str(input("Digite o gênero literário: "))
  status = int(input("Digite 1 para disponível e 0 para indisponível: "))
  quantidade = int(input("Quantidade de livros: "))

  conexao = conectar()
  cursor = conexao.cursor()

  try:
    cursor.execute(
        "INSERT INTO livros (titulo, autor, genero, status, quantidade) VALUES (?, ?, ?, ?, ?)",
        (titulo, autor, genero, status, quantidade)
    )
    conexao.commit()
    print("Livro cadastrado!")
  except sqlite3.IntegrityError:
    print("Não foi possível cadastrar: título repetido ou status diferente de 0 e 1.")
  conexao.close()

def registro_emprestimos():
    print("== REGISTRAR EMPRÉSTIMOS ==")
    id_livro = int(input("Digite o ID do livro: "))
    id_funcionario = int(input("Digite o ID do funcionário: "))
    data_emprestimo = input("Digite a data de hoje (AAAA-MM-DD): ")
    data_devolucao = input("Digite a data de devolução (AAAA-MM-DD): ")

    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute(
            "INSERT INTO emprestimos (id_livro, id_funcionario, data_emprestimo, data_devolucao) VALUES (?, ?, ?, ?)",
            (id_livro, id_funcionario, data_emprestimo, data_devolucao)
        )
        conexao.commit()
        print("Empréstimo registrado")
    except sqlite3.IntegrityError:
        print("Livro ou funcionário não encontrado.")

    conexao.close()

def tabela_emprestimos():
  print("== TABELA EMPRESTIMOS ==")

  conexao = conectar()
  cursor = conexao.cursor()

  cursor.execute("SELECT * FROM emprestimos")

  for linha in cursor.fetchall():
    print(linha)
  conexao.close()

def tabela_funcionarios():
  print("== TABELA FUNCIONARIOS ==")

  conexao = conectar()
  cursor = conexao.cursor()

  cursor.execute("SELECT * FROM funcionarios ORDER BY data_entrada ASC")

  for linha in cursor.fetchall():
    print(linha)
  conexao.close()

def tabela_livros():
  print("== TABELA LIVROS ==")

  conexao = conectar()
  cursor = conexao.cursor()

  cursor.execute("SELECT * FROM livros")

  for linha in cursor.fetchall():
      print(linha)
  conexao.close()

def grafico_genero():
  print("== GRÁFICO DE GÊNEROS ==")

  dados = {
    "Dia": ["Seg", "Ter", "Qua", "Qui", "Sex", "Sáb"],
    "Romance": [5, 8, 2, 5, 7, 1],
    "Suspense": [3, 7, 8, 2, 4, 10],
    "Fantasia": [5, 7, 9, 8, 9, 3]
       }
  df = pd.DataFrame(dados)

  plt.figure(figsize=(10, 5))
  plt.plot(
      df["Romance"],
      marker="o",
      color="pink",
      label="Romance <3"
    )

  plt.plot(
      df["Dia"],
      df["Suspense"],
      marker="o",
      color="lightgreen",
      label="Suspense #"
    )

  plt.plot(
    df["Dia"],
    df["Fantasia"],
    marker="o",
    color="lightblue",
    label="Fantasia * "
    )

  plt.title("Empréstimos da Semana por Gênero: Categorias ***  ")
  plt.xlabel("Dias da semana")
  plt.ylabel("Empréstimos por dia")
  plt.legend()
  plt.grid(alpha=0.3)
  plt.show()
  return escolha

def grafico_semana():
  print("== GRÁFICO DA SEMANA ==")

  dados = {
    "Dia": ["Seg", "Ter", "Qua", "Qui", "Sex", "Sáb"],
    "Emprestimos": [1, 2, 8, 3, 5, 10 ]
    }
  df = pd.DataFrame(dados)

  plt.figure(figsize=(10, 5))
  plt.plot(
  df["Dia"],
  df["Emprestimos"],
  marker="o",
  color="purple",
  label="Empréstimos",
    )

  plt.title("Empréstimos da Semana por Dia")
  plt.xlabel("Dias da semana")
  plt.ylabel("Empréstimos por dia")
  plt.legend()
  plt.grid(alpha=0.3)
  plt.show()



def atualizar_livro():
  print("== ATUALIZAR QUANTIDADE POR LIVRO ==")
  id_livro = int(input("Digite o ID do livro: "))
  quantidade = int(input("Digite a quantidade: "))

  conexao = conectar()
  cursor = conexao.cursor()

  cursor.execute("UPDATE livros SET quantidade = ? WHERE id_livro = ?", (quantidade, id_livro))

  conexao.commit()
  conexao.close()

def deletar_livro():
  print("== DELETAR LIVRO ==")
  id_livro = int(input("Digite o ID do livro que deseja deletar: "))

  conexao = conectar()
  cursor = conexao.cursor()

  try:
    cursor.execute("DELETE FROM livros WHERE id_livro = ?", (id_livro,))
    conexao.commit()
    print("Livro deletado!")
  except sqlite3.IntegrityError:
    print("Não é possível deletar: esse livro tem empréstimos registrados.")

  conexao.close()

def consultar_genero():
  print("== BUSCA POR GÊNERO ==")
  genero = str(input("Gênero para busca: "))

  conexao = conectar()
  cursor = conexao.cursor()

  cursor.execute(
      "SELECT id_livro, titulo, autor, genero, status, quantidade FROM livros WHERE genero LIKE ?",
      ("%" + genero + "%",)
  )

  for linha in cursor.fetchall():
    print(linha)
  conexao.close()

def consultar_quantidade():
  print("== BUSCA POR QUANTIDADE ==")
  min_quantidade = int(input("Mínimo de quantidade para busca: "))
  max_quantidade = int(input("Máximo de quantidade para busca: "))

  conexao = conectar()
  cursor = conexao.cursor()

  cursor.execute(
      "SELECT * FROM livros WHERE quantidade >= ? AND quantidade <= ?",
       (min_quantidade, max_quantidade)
       )

  for linha in cursor.fetchall():
    print(linha)
  conexao.close()

def funcionario_emprestimo():
  print("== FUNCIONÁRIOS RELACIONADOS A EMPRÉSTIMOS ==")

  conexao = conectar()
  cursor = conexao.cursor()

  cursor.execute(
      "SELECT funcionarios.nome_funcionario, livros.titulo, emprestimos.data_emprestimo, emprestimos.data_devolucao "
      "FROM emprestimos "
      "INNER JOIN funcionarios ON funcionarios.id_funcionario = emprestimos.id_funcionario "
      "INNER JOIN livros ON livros.id_livro = emprestimos.id_livro"
  )

  for linha in cursor.fetchall():
    print(linha)
  conexao.close()

def media_emprestimos():
  print("== MÉDIA DE EMPRÉSTIMOS POR GÊNERO ==")

  conexao = conectar()
  cursor = conexao.cursor()

  cursor.execute("SELECT genero, AVG(quantidade) FROM livros GROUP BY genero")

  for linha in cursor.fetchall():
    print(linha)
  conexao.close()

def soma():
  print("== QUANTIDADE TOTAL DE LIVROS ==")

  conexao = conectar()
  cursor = conexao.cursor()

  cursor.execute("SELECT SUM(quantidade) AS total_quantidade FROM livros")

  for linha in cursor.fetchall():
    print(linha)
  conexao.close()

def menor_maior():
  print("== LIVROS COM MENOR E MAIOR QUANTIDADE ==")

  conexao = conectar()
  cursor = conexao.cursor()

  cursor.execute("SELECT MIN(quantidade) AS menor_quantidade, MAX(quantidade) AS maior_quantidade FROM livros")

  for linha in cursor.fetchall():
    print(linha)
  conexao.close()

def encerrar():
    print("Você está encerrando o programa!")


criar_tabelas()
insert_bd_inicial()


while True:
    escolha = menu()
    if escolha == 1:
        cadastro_livros()
    elif escolha == 2:
      registro_emprestimos()
    elif escolha == 3:
      tabela_emprestimos()
    elif escolha == 4:
      tabela_funcionarios()
    elif escolha == 5:
      tabela_livros()
    elif escolha == 6:
      grafico_genero()
    elif escolha == 7:
      grafico_semana()
    elif escolha == 8:
      atualizar_livro()
    elif escolha == 9:
      deletar_livro()
    elif escolha == 10:
      consultar_genero()
    elif escolha == 11:
      consultar_quantidade()
    elif escolha == 12:
      funcionario_emprestimo()
    elif escolha == 13:
      media_emprestimos()
    elif escolha == 14:
      soma()
    elif escolha == 15:
      menor_maior()
    elif escolha == 16:
      encerrar()
      break
    else:
      print("O número digitado não corresponde às opções! Tente novamente.")
