CREATE DATABASE OLAP_VENDAS;

-- 1. Seleciona o banco de dados que você criou.
USE OLAP_VENDAS; 

-- 2. Em seguida, criação da tabela
CREATE TABLE Vendas (
    Regiao VARCHAR(50) NOT NULL,
    Estado VARCHAR(50) NOT NULL,
    Cidade VARCHAR(50) NOT NULL,
    Produto VARCHAR(100) NOT NULL,
    Data DATE NOT NULL,
    Quantidade INT NOT NULL CHECK (Quantidade > 0),
    Valor DECIMAL(10, 2) NOT NULL CHECK (Valor >= 0)
);
-- Opcional: Adicionar um índice para otimizar buscas por data ou produto
CREATE INDEX idx_data ON Vendas (Data);
CREATE INDEX idx_produto ON Vendas (Produto);


-- inserido o registro do popular da tabela venda
INSERT INTO Vendas (Regiao, Estado, Cidade, Produto, Data, Quantidade, Valor) VALUES
-- 50 Registros iniciais (2024 e 2025)
('Nordeste', 'Bahia', 'Salvador', 'Cadeira Ergonômica', '2024-01-05', 2, 450.00),
('Nordeste', 'Bahia', 'Feira de Santana', 'Mesa de Escritório', '2024-01-12', 1, 980.00),
('Nordeste', 'Pernambuco', 'Recife', 'Teclado Mecânico', '2024-01-18', 5, 180.00),
('Nordeste', 'Pernambuco', 'Olinda', 'Monitor 27"', '2024-01-25', 3, 1200.00),
('Nordeste', 'Ceará', 'Fortaleza', 'Cadeira Ergonômica', '2024-02-01', 4, 450.00),
('Nordeste', 'Ceará', 'Juazeiro do Norte', 'Fone de Ouvido', '2024-02-08', 10, 90.00),
('Sudeste', 'São Paulo', 'São Paulo', 'Mesa de Escritório', '2024-02-15', 8, 980.00),
('Sudeste', 'São Paulo', 'Campinas', 'Monitor 27"', '2024-02-22', 5, 1200.00),
('Sudeste', 'Rio de Janeiro', 'Rio de Janeiro', 'Teclado Mecânico', '2024-03-01', 12, 180.00),
('Sudeste', 'Rio de Janeiro', 'Niterói', 'Fone de Ouvido', '2024-03-08', 20, 90.00),
('Sul', 'Paraná', 'Curitiba', 'Cadeira Ergonômica', '2024-03-15', 6, 450.00),
('Sul', 'Paraná', 'Londrina', 'Mesa de Escritório', '2024-03-22', 2, 980.00),
('Sul', 'Rio Grande do Sul', 'Porto Alegre', 'Monitor 27"', '2024-04-01', 4, 1200.00),
('Sul', 'Rio Grande do Sul', 'Caxias do Sul', 'Teclado Mecânico', '2024-04-08', 7, 180.00),
('Centro-Oeste', 'Distrito Federal', 'Brasília', 'Fone de Ouvido', '2024-04-15', 15, 90.00),
('Centro-Oeste', 'Goiás', 'Goiânia', 'Cadeira Ergonômica', '2024-04-22', 3, 450.00),
('Nordeste', 'Bahia', 'Salvador', 'Fone de Ouvido', '2024-05-01', 10, 90.00),
('Nordeste', 'Pernambuco', 'Recife', 'Mesa de Escritório', '2024-05-08', 2, 980.00),
('Sudeste', 'São Paulo', 'São Paulo', 'Cadeira Ergonômica', '2024-05-15', 5, 450.00),
('Sudeste', 'Rio de Janeiro', 'Rio de Janeiro', 'Monitor 27"', '2024-05-22', 3, 1200.00),
('Sul', 'Paraná', 'Curitiba', 'Teclado Mecânico', '2024-06-01', 8, 180.00),
('Sul', 'Rio Grande do Sul', 'Porto Alegre', 'Mesa de Escritório', '2024-06-08', 1, 980.00),
('Nordeste', 'Bahia', 'Salvador', 'Monitor 27"', '2024-06-15', 2, 1200.00),
('Nordeste', 'Pernambuco', 'Recife', 'Cadeira Ergonômica', '2024-06-22', 3, 450.00),
('Sudeste', 'São Paulo', 'São Paulo', 'Fone de Ouvido', '2024-07-01', 25, 90.00),
('Sudeste', 'Rio de Janeiro', 'Rio de Janeiro', 'Cadeira Ergonômica', '2024-07-08', 4, 450.00),
('Sul', 'Paraná', 'Curitiba', 'Fone de Ouvido', '2024-07-15', 15, 90.00),
('Centro-Oeste', 'Distrito Federal', 'Brasília', 'Monitor 27"', '2024-07-22', 2, 1200.00),
('Norte', 'Pará', 'Belém', 'Mesa de Escritório', '2024-08-01', 3, 980.00),
('Norte', 'Amazonas', 'Manaus', 'Cadeira Ergonômica', '2024-08-08', 2, 450.00),
('Nordeste', 'Bahia', 'Salvador', 'Mesa de Escritório', '2024-08-15', 1, 980.00),
('Nordeste', 'Ceará', 'Fortaleza', 'Teclado Mecânico', '2024-08-22', 6, 180.00),
('Sudeste', 'São Paulo', 'Campinas', 'Fone de Ouvido', '2024-09-01', 18, 90.00),
('Sudeste', 'Rio de Janeiro', 'Niterói', 'Mesa de Escritório', '2024-09-08', 2, 980.00),
('Sul', 'Paraná', 'Londrina', 'Cadeira Ergonômica', '2024-09-15', 3, 450.00),
('Sul', 'Rio Grande do Sul', 'Caxias do Sul', 'Monitor 27"', '2024-09-22', 2, 1200.00),
('Centro-Oeste', 'Goiás', 'Goiânia', 'Teclado Mecânico', '2024-10-01', 5, 180.00),
('Norte', 'Pará', 'Belém', 'Fone de Ouvido', '2024-10-08', 10, 90.00),
('Norte', 'Amazonas', 'Manaus', 'Mesa de Escritório', '2024-10-15', 1, 980.00),
('Nordeste', 'Pernambuco', 'Olinda', 'Teclado Mecânico', '2024-10-22', 4, 180.00),
('Nordeste', 'Ceará', 'Juazeiro do Norte', 'Cadeira Ergonômica', '2024-11-01', 2, 450.00),
('Sudeste', 'São Paulo', 'São Paulo', 'Monitor 27"', '2024-11-08', 4, 1200.00),
('Sudeste', 'Rio de Janeiro', 'Rio de Janeiro', 'Fone de Ouvido', '2024-11-15', 30, 90.00),
('Sul', 'Paraná', 'Curitiba', 'Mesa de Escritório', '2024-11-22', 2, 980.00),
('Sul', 'Rio Grande do Sul', 'Porto Alegre', 'Cadeira Ergonômica', '2024-12-01', 3, 450.00),
('Nordeste', 'Bahia', 'Salvador', 'Teclado Mecânico', '2024-12-08', 5, 180.00),
('Nordeste', 'Pernambuco', 'Recife', 'Monitor 27"', '2024-12-15', 2, 1200.00),
('Sudeste', 'São Paulo', 'Campinas', 'Mesa de Escritório', '2024-12-22', 1, 980.00),
('Norte', 'Pará', 'Belém', 'Cadeira Ergonômica', '2025-01-01', 2, 450.00),
('Nordeste', 'Ceará', 'Fortaleza', 'Mesa de Escritório', '2025-01-08', 1, 980.00),
-- 75 Registros restantes (2025 e 2024)
('Nordeste', 'Bahia', 'Feira de Santana', 'Cadeira Ergonômica', '2025-01-15', 3, 450.00),
('Sudeste', 'Rio de Janeiro', 'Rio de Janeiro', 'Monitor 27"', '2025-01-22', 2, 1200.00),
('Sul', 'Paraná', 'Curitiba', 'Teclado Mecânico', '2025-02-01', 4, 180.00),
('Centro-Oeste', 'Distrito Federal', 'Brasília', 'Cadeira Ergonômica', '2025-02-08', 2, 450.00),
('Norte', 'Amazonas', 'Manaus', 'Fone de Ouvido', '2025-02-15', 8, 90.00),
('Nordeste', 'Pernambuco', 'Olinda', 'Mesa de Escritório', '2025-02-22', 1, 980.00),
('Sudeste', 'São Paulo', 'São Paulo', 'Teclado Mecânico', '2025-03-01', 6, 180.00),
('Sudeste', 'Rio de Janeiro', 'Niterói', 'Fone de Ouvido', '2025-03-08', 15, 90.00),
('Sul', 'Rio Grande do Sul', 'Porto Alegre', 'Mesa de Escritório', '2025-03-15', 1, 980.00),
('Nordeste', 'Bahia', 'Salvador', 'Cadeira Ergonômica', '2025-03-22', 4, 450.00),
('Norte', 'Pará', 'Belém', 'Monitor 27"', '2025-04-01', 3, 1200.00),
('Centro-Oeste', 'Goiás', 'Goiânia', 'Mesa de Escritório', '2025-04-08', 1, 980.00),
('Nordeste', 'Ceará', 'Juazeiro do Norte', 'Fone de Ouvido', '2025-04-15', 10, 90.00),
('Sudeste', 'São Paulo', 'Campinas', 'Cadeira Ergonômica', '2025-04-22', 3, 450.00),
('Sul', 'Paraná', 'Londrina', 'Teclado Mecânico', '2025-05-01', 5, 180.00),
('Nordeste', 'Bahia', 'Salvador', 'Monitor 27"', '2025-05-08', 1, 1200.00),
('Nordeste', 'Pernambuco', 'Recife', 'Fone de Ouvido', '2025-05-15', 12, 90.00),
('Sudeste', 'Rio de Janeiro', 'Rio de Janeiro', 'Mesa de Escritório', '2025-05-22', 2, 980.00),
('Sul', 'Rio Grande do Sul', 'Caxias do Sul', 'Cadeira Ergonômica', '2025-06-01', 2, 450.00),
('Norte', 'Amazonas', 'Manaus', 'Teclado Mecânico', '2025-06-08', 4, 180.00),
('Centro-Oeste', 'Distrito Federal', 'Brasília', 'Fone de Ouvido', '2025-06-15', 18, 90.00),
('Nordeste', 'Ceará', 'Fortaleza', 'Monitor 27"', '2025-06-22', 2, 1200.00),
('Sudeste', 'São Paulo', 'São Paulo', 'Cadeira Ergonômica', '2025-07-01', 4, 450.00),
('Sul', 'Paraná', 'Curitiba', 'Mesa de Escritório', '2025-07-08', 1, 980.00),
('Nordeste', 'Bahia', 'Salvador', 'Fone de Ouvido', '2025-07-15', 15, 90.00),
('Norte', 'Pará', 'Belém', 'Teclado Mecânico', '2025-07-22', 5, 180.00),
('Sudeste', 'Rio de Janeiro', 'Niterói', 'Monitor 27"', '2025-08-01', 3, 1200.00),
('Centro-Oeste', 'Goiás', 'Goiânia', 'Cadeira Ergonômica', '2025-08-08', 2, 450.00),
('Sul', 'Rio Grande do Sul', 'Porto Alegre', 'Teclado Mecânico', '2025-08-15', 6, 180.00),
('Nordeste', 'Pernambuco', 'Olinda', 'Cadeira Ergonômica', '2025-08-22', 3, 450.00),
('Sudeste', 'São Paulo', 'Campinas', 'Fone de Ouvido', '2025-09-01', 22, 90.00),
('Norte', 'Amazonas', 'Manaus', 'Monitor 27"', '2025-09-08', 2, 1200.00),
('Centro-Oeste', 'Distrito Federal', 'Brasília', 'Mesa de Escritório', '2025-09-15', 1, 980.00),
('Nordeste', 'Ceará', 'Juazeiro do Norte', 'Mesa de Escritório', '2025-09-22', 1, 980.00),
('Sul', 'Paraná', 'Londrina', 'Fone de Ouvido', '2025-10-01', 10, 90.00),
('Nordeste', 'Bahia', 'Feira de Santana', 'Monitor 27"', '2025-10-08', 2, 1200.00),
('Sudeste', 'Rio de Janeiro', 'Rio de Janeiro', 'Cadeira Ergonômica', '2025-10-15', 3, 450.00),
('Sul', 'Rio Grande do Sul', 'Caxias do Sul', 'Fone de Ouvido', '2025-10-22', 15, 90.00),
('Norte', 'Pará', 'Belém', 'Cadeira Ergonômica', '2025-11-01', 2, 450.00),
('Centro-Oeste', 'Goiás', 'Goiânia', 'Fone de Ouvido', '2025-11-08', 12, 90.00),
('Nordeste', 'Pernambuco', 'Recife', 'Teclado Mecânico', '2025-11-15', 5, 180.00),
('Sudeste', 'São Paulo', 'São Paulo', 'Mesa de Escritório', '2025-11-22', 1, 980.00),
('Sul', 'Paraná', 'Curitiba', 'Cadeira Ergonômica', '2025-12-01', 4, 450.00),
('Norte', 'Amazonas', 'Manaus', 'Mesa de Escritório', '2025-12-08', 1, 980.00),
('Centro-Oeste', 'Distrito Federal', 'Brasília', 'Teclado Mecânico', '2025-12-15', 5, 180.00),
('Nordeste', 'Ceará', 'Fortaleza', 'Cadeira Ergonômica', '2025-12-22', 3, 450.00),
('Nordeste', 'Bahia', 'Salvador', 'Mesa de Escritório', '2024-01-01', 1, 980.00),
('Nordeste', 'Pernambuco', 'Recife', 'Cadeira Ergonômica', '2024-01-02', 2, 450.00),
('Nordeste', 'Ceará', 'Fortaleza', 'Monitor 27"', '2024-01-03', 1, 1200.00),
('Sudeste', 'São Paulo', 'São Paulo', 'Fone de Ouvido', '2024-01-04', 10, 90.00),
('Sudeste', 'Rio de Janeiro', 'Rio de Janeiro', 'Mesa de Escritório', '2024-01-05', 2, 980.00),
('Sul', 'Paraná', 'Curitiba', 'Teclado Mecânico', '2024-01-06', 3, 180.00),
('Sul', 'Rio Grande do Sul', 'Porto Alegre', 'Cadeira Ergonômica', '2024-01-07', 2, 450.00),
('Centro-Oeste', 'Distrito Federal', 'Brasília', 'Monitor 27"', '2024-01-08', 1, 1200.00),
('Norte', 'Pará', 'Belém', 'Fone de Ouvido', '2024-01-09', 5, 90.00),
('Norte', 'Amazonas', 'Manaus', 'Teclado Mecânico', '2024-01-10', 2, 180.00),
('Nordeste', 'Bahia', 'Salvador', 'Cadeira Ergonômica', '2024-01-11', 3, 450.00),
('Nordeste', 'Pernambuco', 'Olinda', 'Fone de Ouvido', '2024-01-12', 8, 90.00),
('Nordeste', 'Ceará', 'Juazeiro do Norte', 'Teclado Mecânico', '2024-01-13', 4, 180.00),
('Sudeste', 'São Paulo', 'Campinas', 'Monitor 27"', '2024-01-14', 2, 1200.00),
('Sudeste', 'Rio de Janeiro', 'Niterói', 'Cadeira Ergonômica', '2024-01-15', 3, 450.00),
('Sul', 'Paraná', 'Londrina', 'Mesa de Escritório', '2024-01-16', 1, 980.00),
('Sul', 'Rio Grande do Sul', 'Caxias do Sul', 'Fone de Ouvido', '2024-01-17', 10, 90.00),
('Centro-Oeste', 'Goiás', 'Goiânia', 'Monitor 27"', '2024-01-18', 2, 1200.00),
('Norte', 'Pará', 'Belém', 'Cadeira Ergonômica', '2024-01-19', 2, 450.00),
('Norte', 'Amazonas', 'Manaus', 'Mesa de Escritório', '2024-01-20', 1, 980.00),
('Nordeste', 'Bahia', 'Feira de Santana', 'Teclado Mecânico', '2024-01-21', 3, 180.00),
('Nordeste', 'Pernambuco', 'Recife', 'Fone de Ouvido', '2024-01-22', 12, 90.00),
('Sudeste', 'São Paulo', 'São Paulo', 'Monitor 27"', '2024-01-23', 3, 1200.00),
('Sudeste', 'Rio de Janeiro', 'Rio de Janeiro', 'Cadeira Ergonômica', '2024-01-24', 2, 450.00),
('Sul', 'Paraná', 'Curitiba', 'Mesa de Escritório', '2024-01-25', 1, 980.00),
('Centro-Oeste', 'Distrito Federal', 'Brasília', 'Fone de Ouvido', '2024-01-26', 15, 90.00),
('Norte', 'Pará', 'Belém', 'Teclado Mecânico', '2024-01-27', 4, 180.00),
('Nordeste', 'Ceará', 'Fortaleza', 'Mesa de Escritório', '2024-01-28', 1, 980.00),
('Sudeste', 'São Paulo', 'Campinas', 'Teclado Mecânico', '2024-01-29', 5, 180.00),
('Sul', 'Rio Grande do Sul', 'Porto Alegre', 'Fone de Ouvido', '2024-01-30', 10, 90.00),
('Nordeste', 'Bahia', 'Salvador', 'Monitor 27"', '2024-01-31', 2, 1200.00),
('Norte', 'Amazonas', 'Manaus', 'Cadeira Ergonômica', '2024-02-01', 2, 450.00),
('Sudeste', 'Rio de Janeiro', 'Niterói', 'Mesa de Escritório', '2024-02-02', 1, 980.00),
('Centro-Oeste', 'Goiás', 'Goiânia', 'Teclado Mecânico', '2024-02-03', 3, 180.00),
('Nordeste', 'Pernambuco', 'Olinda', 'Monitor 27"', '2024-02-04', 2, 1200.00),
('Sul', 'Paraná', 'Londrina', 'Cadeira Ergonômica', '2024-02-05', 3, 450.00),
('Sudeste', 'São Paulo', 'São Paulo', 'Fone de Ouvido', '2024-02-06', 20, 90.00),
('Sul', 'Rio Grande do Sul', 'Caxias do Sul', 'Mesa de Escritório', '2024-02-07', 1, 980.00),
('Nordeste', 'Ceará', 'Juazeiro do Norte', 'Cadeira Ergonômica', '2024-02-08', 2, 450.00),
('Norte', 'Pará', 'Belém', 'Monitor 27"', '2024-02-09', 2, 1200.00),
('Centro-Oeste', 'Distrito Federal', 'Brasília', 'Cadeira Ergonômica', '2024-02-10', 3, 450.00),
('Nordeste', 'Bahia', 'Feira de Santana', 'Fone de Ouvido', '2024-02-11', 10, 90.00),
('Sudeste', 'Rio de Janeiro', 'Rio de Janeiro', 'Teclado Mecânico', '2024-02-12', 5, 180.00),
('Norte', 'Amazonas', 'Manaus', 'Fone de Ouvido', '2024-02-13', 15, 90.00),
('Sul', 'Paraná', 'Curitiba', 'Monitor 27"', '2024-02-14', 2, 1200.00),
('Nordeste', 'Pernambuco', 'Recife', 'Mesa de Escritório', '2024-02-15', 1, 980.00),
('Centro-Oeste', 'Goiás', 'Goiânia', 'Cadeira Ergonômica', '2024-02-16', 2, 450.00),
('Sudeste', 'São Paulo', 'Campinas', 'Mesa de Escritório', '2024-02-17', 1, 980.00),
('Norte', 'Pará', 'Belém', 'Cadeira Ergonômica', '2024-02-18', 3, 450.00),
('Sul', 'Rio Grande do Sul', 'Porto Alegre', 'Teclado Mecânico', '2024-02-19', 4, 180.00),
('Nordeste', 'Ceará', 'Fortaleza', 'Fone de Ouvido', '2024-02-20', 12, 90.00),
('Nordeste', 'Bahia', 'Salvador', 'Teclado Mecânico', '2024-02-21', 3, 180.00),
('Sudeste', 'Rio de Janeiro', 'Niterói', 'Monitor 27"', '2024-02-22', 2, 1200.00),
('Sul', 'Paraná', 'Londrina', 'Fone de Ouvido', '2024-02-23', 8, 90.00),
('Centro-Oeste', 'Distrito Federal', 'Brasília', 'Mesa de Escritório', '2024-02-24', 1, 980.00),
('Nordeste', 'Pernambuco', 'Olinda', 'Cadeira Ergonômica', '2024-02-25', 2, 450.00),
('Norte', 'Amazonas', 'Manaus', 'Monitor 27"', '2024-02-26', 2, 1200.00),
('Sudeste', 'São Paulo', 'São Paulo', 'Mesa de Escritório', '2024-02-27', 1, 980.00),
('Sul', 'Rio Grande do Sul', 'Caxias do Sul', 'Cadeira Ergonômica', '2024-02-28', 3, 450.00);


	-- Esse é comando de verificação e contagem
SELECT COUNT(*) AS TotalRegistros FROM Vendas;


--  GERA UM CUBO DE DADOS/RELATÓRIO HIERÁRQUICO EM UMA ÚNICA CONSULTA (OLAP) */
SELECT
    Regiao,
    -- Calcula a Receita Total (Soma de Quantidade * Valor unitário)
    SUM(Quantidade * Valor) AS ReceitaTotal
FROM
    Vendas
GROUP BY
    Regiao
ORDER BY
    ReceitaTotal DESC;
    
   --  FUNÇÃO: GERA UM RELATÓRIO DETALHADO POR REGIÃO E PRODUTO USANDO AGRUPAMENTO TRADICIONAL (GROUP BY) 
SELECT
    Estado,
    Cidade,
    -- Calcula a Receita Total (Soma de Quantidade * Valor unitário)
    SUM(Quantidade * Valor) AS ReceitaTotal
FROM
    Vendas
GROUP BY
    Estado,
    Cidade
ORDER BY
    Estado ASC,
    ReceitaTotal DESC;
    

-- FUNÇÃO: REALIZA ANÁLISE TOP-N PARA ENCONTRAR O PRODUTO MAIS VENDIDO (RANK 1) EM CADA REGIÃO.    
    WITH VendasPorProdutoRegiao AS (
    -- 1. Calcula a Quantidade Total Vendida por Região e Produto
    SELECT
        Regiao,
        Produto,
        SUM(Quantidade) AS QuantidadeTotal
    FROM
        Vendas
    GROUP BY
        Regiao,
        Produto
),
Rankeamento AS (
    -- 2. Classifica (rankeia) os produtos DENTRO de cada Região
    SELECT
        Regiao,
        Produto,
        QuantidadeTotal,
        -- Classifica o produto (RANK) dentro de cada partição (Regiao)
        RANK() OVER (PARTITION BY Regiao ORDER BY QuantidadeTotal DESC) AS Posicao
    FROM
        VendasPorProdutoRegiao
)
-- 3. Seleciona apenas os produtos que ficaram em 1º lugar em cada Região
SELECT
    Regiao,
    Produto,
    QuantidadeTotal
FROM
    Rankeamento
WHERE
    Posicao = 1
ORDER BY
    Regiao;
    
    
    
 --  FUNÇÃO: GERA UM RELATÓRIO HIERÁRQUICO COMPLETO (OLAP) COM SUBTOTAIS POR CIDADE, ESTADO, REGIÃO E TOTAL GERAL.   
SELECT
    Regiao,
    Estado,
    Cidade,
    -- Calcula a Receita Total (Fato)
    SUM(Quantidade * Valor) AS ReceitaTotal
FROM
    Vendas
GROUP BY
    Regiao,
    Estado,
    Cidade
    -- A sintaxe do MySQL exige 'WITH ROLLUP' no final do GROUP BY
    WITH ROLLUP
ORDER BY
    Regiao,
    Estado,
    Cidade;
    
  -- FUNÇÃO: SIMULA O COMANDO OLAP 'CUBE' (GERAR TODAS AS PERMUTAÇÕES DE SUBTOTAIS) NO MYSQL USANDO O UNION ALL.  
SELECT 'Total por Região, Estado, Cidade' AS TipoAgregacao, Regiao, Estado, Cidade, SUM(Quantidade * Valor) AS ReceitaTotal FROM Vendas GROUP BY Regiao, Estado, Cidade
UNION ALL
SELECT 'Subtotal por Região, Estado' AS TipoAgregacao, Regiao, Estado, NULL, SUM(Quantidade * Valor) FROM Vendas GROUP BY Regiao, Estado
UNION ALL
SELECT 'Subtotal por Região' AS TipoAgregacao, Regiao, NULL, NULL, SUM(Quantidade * Valor) FROM Vendas GROUP BY Regiao
UNION ALL
-- Combinação que o ROLLUP não cobre (Total por Cidade, ignorando a hierarquia Região/Estado)
SELECT 'Total por Cidade (CUBE)' AS TipoAgregacao, NULL, NULL, Cidade, SUM(Quantidade * Valor) FROM Vendas GROUP BY Cidade
UNION ALL
-- Total Geral
SELECT 'Total Geral' AS TipoAgregacao, NULL, NULL, NULL, SUM(Quantidade * Valor) FROM Vendas;



-- apagar tudo registrado!
DROP TABLE Vendas;

