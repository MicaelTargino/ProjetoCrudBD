USE supermercado_db;

DELIMITER //

CREATE PROCEDURE sp_relatorio_mensal_vendedor(IN p_mes INT, IN p_ano INT)
BEGIN
    SELECT
        ve.codigo AS codigo_vendedor,
        ve.nome AS nome_vendedor,
        COUNT(v.codigo) AS total_vendas,
        COALESCE(SUM(
            (SELECT SUM(iv.quantidade * iv.preco_unitario)
             FROM itens_venda iv
             WHERE iv.codigo_venda = v.codigo)
            * (1 - v.desconto_total / 100)
        ), 0) AS valor_total,
        AVG(
            (SELECT SUM(iv.quantidade * iv.preco_unitario)
             FROM itens_venda iv
             WHERE iv.codigo_venda = v.codigo)
            * (1 - v.desconto_total / 100)
        ) AS ticket_medio
    FROM vendedores ve
    LEFT JOIN vendas v ON ve.codigo = v.codigo_vendedor
        AND v.status = 'concluida'
        AND MONTH(v.data_venda) = p_mes
        AND YEAR(v.data_venda) = p_ano
    GROUP BY ve.codigo, ve.nome
    ORDER BY valor_total DESC;
END //

DELIMITER ;
