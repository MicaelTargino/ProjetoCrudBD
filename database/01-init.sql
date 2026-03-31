SET NAMES utf8mb4;
SET CHARACTER SET utf8mb4;
SET character_set_connection=utf8mb4;

CREATE DATABASE IF NOT EXISTS supermercado_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE supermercado_db;

ALTER DATABASE supermercado_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS produtos (
    codigo INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
    preco DECIMAL(10, 2) NOT NULL,
    quantidade_estoque INT NOT NULL DEFAULT 0,
    categoria VARCHAR(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
    fornecedor VARCHAR(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
    local_fabricacao VARCHAR(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT '',
    INDEX idx_nome (nome),
    INDEX idx_categoria (categoria),
    INDEX idx_fornecedor (fornecedor),
    INDEX idx_preco (preco),
    INDEX idx_local_fabricacao (local_fabricacao)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS clientes (
    codigo INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
    cpf VARCHAR(14) UNIQUE NOT NULL,
    email VARCHAR(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
    telefone VARCHAR(20),
    endereco VARCHAR(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
    cidade VARCHAR(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT '',
    torce_flamengo BOOLEAN DEFAULT FALSE,
    assiste_one_piece BOOLEAN DEFAULT FALSE,
    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_nome (nome),
    INDEX idx_cpf (cpf),
    INDEX idx_cidade (cidade)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS vendedores (
    codigo INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
    cpf VARCHAR(14) UNIQUE NOT NULL,
    email VARCHAR(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
    telefone VARCHAR(20),
    data_admissao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_nome (nome),
    INDEX idx_cpf (cpf)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS vendas (
    codigo INT AUTO_INCREMENT PRIMARY KEY,
    codigo_cliente INT,
    codigo_vendedor INT NOT NULL,
    data_venda TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    forma_pagamento VARCHAR(30) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
    status_pagamento VARCHAR(30) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT 'confirmado',
    desconto_total DECIMAL(5, 2) DEFAULT 0,
    status VARCHAR(20) DEFAULT 'pendente',
    FOREIGN KEY (codigo_cliente) REFERENCES clientes(codigo) ON DELETE SET NULL,
    FOREIGN KEY (codigo_vendedor) REFERENCES vendedores(codigo) ON DELETE RESTRICT,
    INDEX idx_data_venda (data_venda),
    INDEX idx_status (status),
    INDEX idx_vendedor (codigo_vendedor),
    INDEX idx_status_pagamento (status_pagamento)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS itens_venda (
    codigo INT AUTO_INCREMENT PRIMARY KEY,
    codigo_venda INT NOT NULL,
    codigo_produto INT NOT NULL,
    quantidade INT NOT NULL,
    preco_unitario DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (codigo_venda) REFERENCES vendas(codigo) ON DELETE CASCADE,
    FOREIGN KEY (codigo_produto) REFERENCES produtos(codigo) ON DELETE RESTRICT,
    INDEX idx_venda (codigo_venda),
    INDEX idx_produto (codigo_produto)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- VIEW: Resumo de vendas por vendedor
CREATE OR REPLACE VIEW vw_vendas_por_vendedor AS
SELECT
    ve.codigo AS codigo_vendedor,
    ve.nome AS nome_vendedor,
    MONTH(v.data_venda) AS mes,
    YEAR(v.data_venda) AS ano,
    COUNT(v.codigo) AS total_vendas,
    COALESCE(SUM(
        (SELECT SUM(iv.quantidade * iv.preco_unitario)
         FROM itens_venda iv
         WHERE iv.codigo_venda = v.codigo)
        * (1 - v.desconto_total / 100)
    ), 0) AS valor_total
FROM vendedores ve
LEFT JOIN vendas v ON ve.codigo = v.codigo_vendedor AND v.status = 'concluida'
GROUP BY ve.codigo, ve.nome, MONTH(v.data_venda), YEAR(v.data_venda);

-- STORED PROCEDURE será criada via arquivo separado (02-procedures.sql)

-- Dados iniciais de produtos
DELETE FROM itens_venda;
DELETE FROM vendas;
DELETE FROM produtos;
INSERT INTO produtos (nome, preco, quantidade_estoque, categoria, fornecedor, local_fabricacao) VALUES
('Arroz Branco 5kg', 25.90, 100, 'Alimentos', 'Fornecedor ABC', 'Campina Grande'),
('Feijão Preto 1kg', 8.50, 150, 'Alimentos', 'Fornecedor ABC', 'João Pessoa'),
('Óleo de Soja 900ml', 6.90, 200, 'Alimentos', 'Indústria XYZ', 'Mari'),
('Açúcar Cristal 1kg', 4.50, 180, 'Alimentos', 'Usina Doce', 'Mari'),
('Café em Pó 500g', 18.90, 80, 'Bebidas', 'Torrefadora Sul', 'Recife'),
('Leite Integral 1L', 5.90, 120, 'Laticínios', 'Fazenda Feliz', 'Sousa'),
('Macarrão Espaguete 500g', 3.90, 250, 'Alimentos', 'Massas Brasil', 'Mari'),
('Molho de Tomate 340g', 2.50, 300, 'Alimentos', 'Indústria XYZ', 'João Pessoa'),
('Sabonete em Barra', 2.20, 400, 'Higiene', 'Clean Corp', 'Recife'),
('Detergente Líquido 500ml', 2.90, 350, 'Limpeza', 'Clean Corp', 'Campina Grande'),
('Papel Higiênico 4 rolos', 12.90, 150, 'Higiene', 'Paper Plus', 'João Pessoa'),
('Água Mineral 1,5L', 3.50, 200, 'Bebidas', 'Fonte Natural', 'Mari'),
('Biscoito Recheado 140g', 3.20, 180, 'Alimentos', 'Biscoitos Top', 'Campina Grande'),
('Refrigerante 2L', 7.90, 100, 'Bebidas', 'Bebidas Sul', 'Recife'),
('Creme Dental 90g', 5.50, 250, 'Higiene', 'Clean Corp', 'João Pessoa');

-- Dados iniciais de clientes
DELETE FROM clientes;
INSERT INTO clientes (nome, cpf, email, telefone, endereco, cidade, torce_flamengo, assiste_one_piece) VALUES
('João Silva', '12345678901', 'joao@email.com', '11987654321', 'Rua A, 123', 'João Pessoa', TRUE, FALSE),
('Maria Santos', '98765432102', 'maria@email.com', '11912345678', 'Av. B, 456', 'Sousa', FALSE, TRUE),
('Pedro Oliveira', '45678912303', 'pedro@email.com', '11955555555', 'Rua C, 789', 'Campina Grande', FALSE, FALSE),
('Ana Costa', '78912345604', 'ana@email.com', '11966666666', 'Av. D, 321', 'Sousa', TRUE, TRUE),
('Carlos Lima', '32165498705', 'carlos@email.com', '11977777777', 'Rua E, 654', 'Mari', FALSE, FALSE);

-- Dados iniciais de vendedores
DELETE FROM vendedores;
INSERT INTO vendedores (nome, cpf, email, telefone) VALUES
('Lucas Ferreira', '11122233344', 'lucas@supermercado.com', '11988881111'),
('Bruna Almeida', '55566677788', 'bruna@supermercado.com', '11988882222'),
('Rafael Souza', '99900011122', 'rafael@supermercado.com', '11988883333');
