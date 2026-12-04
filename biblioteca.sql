CREATE TABLE livros (
  id_livro INTEGER PRIMARY KEY AUTOINCREMENT,
  titulo VARCHAR(50) NOT NULL UNIQUE,
  autor VARCHAR(30) NOT NULL,
  status INTEGER NOT NULL,
  quantidade INTEGER NOT NULL
);

CREATE TABLE funcionarios (
  id_funcionario INTEGER PRIMARY KEY AUTOINCREMENT,
  nome_funcionario VARCHAR(50) NOT NULL,
  assistencias INTEGER NOT NULL,
  data_entrada DATE NOT NULL
);

CREATE TABLE emprestimos (
  id_emprestimo INTEGER PRIMARY KEY AUTOINCREMENT,
  titulo_emprestimo VARCHAR(50) NOT NULL UNIQUE,
  autor_emprestimo VARCHAR(30) NOT NULL,
  data_emprestimo DATE NOT NULL,
  data_devolucao DATE NOT NULL
);

INSERT INTO funcionarios (nome_funcionario, assistencias, data_entrada) VALUES ('Cintia', 3, '2024-02-15');
INSERT INTO funcionarios (nome_funcionario, assistencias, data_entrada) VALUES ('Tiago', 7, '2015-06-28');
INSERT INTO funcionarios (nome_funcionario, assistencias, data_entrada) VALUES ('Silvia', 2, '2025-08-02');

INSERT INTO livros (titulo, autor, status, quantidade) VALUES ('Verity', 'Colleen Hoover', 1, 6),
                                                              ('A Ultima Carta', 'Rebecca Yarros', 0, 20),
                                                              ('Harry Potter: O Calice de fogo', 'J. K. Rowling', 0, 3),
                                                              ('Jantar Secreto', 'Raphael Montes', 0, 10),
                                                              ('A Culpa é das Estrelas', 'John Green', 1, 16),
                                                              ('Suicidas', 'Raphael Montes', 1, 19),
                                                              ('A Corte de Espinho e Rosas', 'Sarah J. Maas', 0, 5),
                                                              ('A Empregada', 'Freida McFadden', 1, 2),
                                                              ('Cronicas de Narnia', 'C. S. Lewis', 1, 13),
                                                              ('Senhor dos Anéis', 'J. R. R. Tolkien', 1, 18);
                                                             
insert into emprestimos (titulo_emprestimo, autor_emprestimo, data_emprestimo, data_devolucao) VALUES ('A Empregada', 'Freida McFadden', '2026-12-03', '2026-12-18'),              
                                                                                                      ('Cronicas de Narnia', 'C. S. Lewis', '2026-07-03', '2026-07-18'),
                                                                                                      ('Suicidas', 'Raphael Montes', '2023-08-03', '2023-08-18'),
                                                                                                      ('A Corte de Espinho e Rosas', 'Sarah J. Maas', '2025-05-03', '2025-05-18');
 SELECT * from livros;
 select * from funcionarios;
 SELECT * FROM emprestimos;                                                                                                      
                                                                                                       
 
SELECT nome_funcionario, data_entrada FROM funcionarios ORDER BY data_entrada ASC;
SELECT nome_funcionario, data_entrada FROM funcionarios ORDER BY data_entrada DESC;
SELECT SUM (quantidade) AS total_quantidade FROM livros;
SELECT COUNT(*) AS total_livros FROM livros;
SELECT AVG(data_devolucao) AS media_emprestimos FROM emprestimos;

SELECT titulo, quantidade FROM livros WHERE titulo like '%Verity%';
UPDATE livros SET quantidade = 0 WHERE id_livro = 2;
SELECT * from livros;
DELETE FROM livros WHERE id_livro = 2;