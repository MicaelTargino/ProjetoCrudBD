from typing import List, Optional, Dict, Any
from conexao_bd import ConexaoBD
from modelos import Produto, Cliente, Vendedor, Venda
from datetime import datetime

class GerenciadorProdutos:
    def __init__(self, conexao: ConexaoBD):
        self.conexao = conexao

    def inserir(self, produto: Produto) -> Optional[int]:
        query = """
            INSERT INTO produtos (nome, preco, quantidade_estoque, categoria, fornecedor, local_fabricacao)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        parametros = (
            produto.nome,
            produto.preco,
            produto.quantidade_estoque,
            produto.categoria,
            produto.fornecedor,
            produto.local_fabricacao
        )

        codigo = self.conexao.executar_insert(query, parametros)
        if codigo:
            produto.codigo = codigo
        return codigo

    def alterar(self, produto: Produto) -> bool:
        query = """
            UPDATE produtos
            SET nome = %s, preco = %s, quantidade_estoque = %s,
                categoria = %s, fornecedor = %s, local_fabricacao = %s
            WHERE codigo = %s
        """
        parametros = (
            produto.nome,
            produto.preco,
            produto.quantidade_estoque,
            produto.categoria,
            produto.fornecedor,
            produto.local_fabricacao,
            produto.codigo
        )

        linhas_afetadas = self.conexao.executar_update(query, parametros)
        return linhas_afetadas > 0

    def pesquisar_por_nome(self, nome: str) -> List[Produto]:
        query = "SELECT * FROM produtos WHERE nome LIKE %s"
        parametros = (f"%{nome}%",)

        resultados = self.conexao.executar_query(query, parametros)
        return self._converter_para_produtos(resultados)

    def remover(self, codigo: int) -> bool:
        query = "DELETE FROM produtos WHERE codigo = %s"
        parametros = (codigo,)

        linhas_afetadas = self.conexao.executar_delete(query, parametros)
        return linhas_afetadas > 0

    def listar_todos(self) -> List[Produto]:
        query = "SELECT * FROM produtos ORDER BY nome"

        resultados = self.conexao.executar_query(query)
        return self._converter_para_produtos(resultados)

    def exibir_um(self, codigo: int) -> Optional[Produto]:
        query = "SELECT * FROM produtos WHERE codigo = %s"
        parametros = (codigo,)

        resultados = self.conexao.executar_query(query, parametros)
        produtos = self._converter_para_produtos(resultados)
        return produtos[0] if produtos else None

    def buscar_por_categoria(self, categoria: str) -> List[Produto]:
        query = "SELECT * FROM produtos WHERE categoria = %s ORDER BY nome"
        parametros = (categoria,)

        resultados = self.conexao.executar_query(query, parametros)
        return self._converter_para_produtos(resultados)

    def buscar_por_fornecedor(self, fornecedor: str) -> List[Produto]:
        query = "SELECT * FROM produtos WHERE fornecedor LIKE %s ORDER BY nome"
        parametros = (f"%{fornecedor}%",)

        resultados = self.conexao.executar_query(query, parametros)
        return self._converter_para_produtos(resultados)

    def buscar_por_faixa_preco(self, preco_min: float, preco_max: float) -> List[Produto]:
        query = "SELECT * FROM produtos WHERE preco BETWEEN %s AND %s ORDER BY preco"
        parametros = (preco_min, preco_max)

        resultados = self.conexao.executar_query(query, parametros)
        return self._converter_para_produtos(resultados)

    def buscar_fabricados_em_mari(self) -> List[Produto]:
        query = "SELECT * FROM produtos WHERE LOWER(local_fabricacao) = 'mari' ORDER BY nome"

        resultados = self.conexao.executar_query(query)
        return self._converter_para_produtos(resultados)

    def atualizar_estoque(self, codigo: int, quantidade: int, operacao: str = "adicionar") -> bool:
        produto = self.exibir_um(codigo)
        if not produto:
            return False

        if operacao == "adicionar":
            nova_quantidade = produto.quantidade_estoque + quantidade
        elif operacao == "remover":
            if produto.quantidade_estoque < quantidade:
                return False
            nova_quantidade = produto.quantidade_estoque - quantidade
        else:
            return False

        query = "UPDATE produtos SET quantidade_estoque = %s WHERE codigo = %s"
        parametros = (nova_quantidade, codigo)

        linhas_afetadas = self.conexao.executar_update(query, parametros)
        return linhas_afetadas > 0

    def obter_produtos_em_falta(self, quantidade_minima: int = 10) -> List[Produto]:
        query = "SELECT * FROM produtos WHERE quantidade_estoque < %s ORDER BY quantidade_estoque"
        parametros = (quantidade_minima,)

        resultados = self.conexao.executar_query(query, parametros)
        return self._converter_para_produtos(resultados)

    def obter_produtos_estoque_baixo_funcionario(self) -> List[Produto]:
        """Filtro exclusivo para funcionários: produtos com menos de 5 unidades."""
        return self.obter_produtos_em_falta(5)

    def _converter_para_produtos(self, resultados: List[Dict]) -> List[Produto]:
        produtos = []
        if resultados:
            for resultado in resultados:
                produto = Produto(
                    codigo=resultado['codigo'],
                    nome=resultado['nome'],
                    preco=float(resultado['preco']),
                    quantidade_estoque=resultado['quantidade_estoque'],
                    categoria=resultado['categoria'],
                    fornecedor=resultado['fornecedor'],
                    local_fabricacao=resultado.get('local_fabricacao', '')
                )
                produtos.append(produto)
        return produtos


class GerenciadorClientes:
    def __init__(self, conexao: ConexaoBD):
        self.conexao = conexao

    def inserir(self, cliente: Cliente) -> Optional[int]:
        query = """
            INSERT INTO clientes (nome, cpf, email, telefone, endereco, cidade, torce_flamengo, assiste_one_piece)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        parametros = (
            cliente.nome,
            cliente.cpf,
            cliente.email,
            cliente.telefone,
            cliente.endereco,
            cliente.cidade,
            cliente.torce_flamengo,
            cliente.assiste_one_piece
        )

        codigo = self.conexao.executar_insert(query, parametros)
        if codigo:
            cliente.codigo = codigo
        return codigo

    def alterar(self, cliente: Cliente) -> bool:
        query = """
            UPDATE clientes
            SET nome = %s, cpf = %s, email = %s, telefone = %s, endereco = %s,
                cidade = %s, torce_flamengo = %s, assiste_one_piece = %s
            WHERE codigo = %s
        """
        parametros = (
            cliente.nome,
            cliente.cpf,
            cliente.email,
            cliente.telefone,
            cliente.endereco,
            cliente.cidade,
            cliente.torce_flamengo,
            cliente.assiste_one_piece,
            cliente.codigo
        )

        linhas_afetadas = self.conexao.executar_update(query, parametros)
        return linhas_afetadas > 0

    def pesquisar_por_nome(self, nome: str) -> List[Cliente]:
        query = "SELECT * FROM clientes WHERE nome LIKE %s"
        parametros = (f"%{nome}%",)

        resultados = self.conexao.executar_query(query, parametros)
        return self._converter_para_clientes(resultados)

    def remover(self, codigo: int) -> bool:
        query = "DELETE FROM clientes WHERE codigo = %s"
        parametros = (codigo,)

        linhas_afetadas = self.conexao.executar_delete(query, parametros)
        return linhas_afetadas > 0

    def listar_todos(self) -> List[Cliente]:
        query = "SELECT * FROM clientes ORDER BY nome"

        resultados = self.conexao.executar_query(query)
        return self._converter_para_clientes(resultados)

    def exibir_um(self, codigo: int) -> Optional[Cliente]:
        query = "SELECT * FROM clientes WHERE codigo = %s"
        parametros = (codigo,)

        resultados = self.conexao.executar_query(query, parametros)
        clientes = self._converter_para_clientes(resultados)
        return clientes[0] if clientes else None

    def buscar_por_cpf(self, cpf: str) -> Optional[Cliente]:
        query = "SELECT * FROM clientes WHERE cpf = %s"
        parametros = (cpf,)

        resultados = self.conexao.executar_query(query, parametros)
        clientes = self._converter_para_clientes(resultados)
        return clientes[0] if clientes else None

    def buscar_por_email(self, email: str) -> Optional[Cliente]:
        query = "SELECT * FROM clientes WHERE email = %s"
        parametros = (email,)

        resultados = self.conexao.executar_query(query, parametros)
        clientes = self._converter_para_clientes(resultados)
        return clientes[0] if clientes else None

    def verificar_cpf_existe(self, cpf: str, excluir_codigo: Optional[int] = None) -> bool:
        if excluir_codigo:
            query = "SELECT COUNT(*) as total FROM clientes WHERE cpf = %s AND codigo != %s"
            parametros = (cpf, excluir_codigo)
        else:
            query = "SELECT COUNT(*) as total FROM clientes WHERE cpf = %s"
            parametros = (cpf,)

        resultado = self.conexao.executar_query(query, parametros)
        return resultado[0]['total'] > 0 if resultado else False

    def _converter_para_clientes(self, resultados: List[Dict]) -> List[Cliente]:
        clientes = []
        if resultados:
            for resultado in resultados:
                cliente = Cliente(
                    codigo=resultado['codigo'],
                    nome=resultado['nome'],
                    cpf=resultado['cpf'],
                    email=resultado['email'],
                    telefone=resultado['telefone'],
                    endereco=resultado['endereco'],
                    cidade=resultado.get('cidade', ''),
                    torce_flamengo=bool(resultado.get('torce_flamengo', False)),
                    assiste_one_piece=bool(resultado.get('assiste_one_piece', False))
                )
                clientes.append(cliente)
        return clientes


class GerenciadorVendedores:
    def __init__(self, conexao: ConexaoBD):
        self.conexao = conexao

    def inserir(self, vendedor: Vendedor) -> Optional[int]:
        query = """
            INSERT INTO vendedores (nome, cpf, email, telefone)
            VALUES (%s, %s, %s, %s)
        """
        parametros = (
            vendedor.nome,
            vendedor.cpf,
            vendedor.email,
            vendedor.telefone
        )

        codigo = self.conexao.executar_insert(query, parametros)
        if codigo:
            vendedor.codigo = codigo
        return codigo

    def alterar(self, vendedor: Vendedor) -> bool:
        query = """
            UPDATE vendedores
            SET nome = %s, cpf = %s, email = %s, telefone = %s
            WHERE codigo = %s
        """
        parametros = (
            vendedor.nome,
            vendedor.cpf,
            vendedor.email,
            vendedor.telefone,
            vendedor.codigo
        )

        linhas_afetadas = self.conexao.executar_update(query, parametros)
        return linhas_afetadas > 0

    def pesquisar_por_nome(self, nome: str) -> List[Vendedor]:
        query = "SELECT * FROM vendedores WHERE nome LIKE %s"
        parametros = (f"%{nome}%",)

        resultados = self.conexao.executar_query(query, parametros)
        return self._converter_para_vendedores(resultados)

    def remover(self, codigo: int) -> bool:
        query = "DELETE FROM vendedores WHERE codigo = %s"
        parametros = (codigo,)

        linhas_afetadas = self.conexao.executar_delete(query, parametros)
        return linhas_afetadas > 0

    def listar_todos(self) -> List[Vendedor]:
        query = "SELECT * FROM vendedores ORDER BY nome"

        resultados = self.conexao.executar_query(query)
        return self._converter_para_vendedores(resultados)

    def exibir_um(self, codigo: int) -> Optional[Vendedor]:
        query = "SELECT * FROM vendedores WHERE codigo = %s"
        parametros = (codigo,)

        resultados = self.conexao.executar_query(query, parametros)
        vendedores = self._converter_para_vendedores(resultados)
        return vendedores[0] if vendedores else None

    def verificar_cpf_existe(self, cpf: str, excluir_codigo: Optional[int] = None) -> bool:
        if excluir_codigo:
            query = "SELECT COUNT(*) as total FROM vendedores WHERE cpf = %s AND codigo != %s"
            parametros = (cpf, excluir_codigo)
        else:
            query = "SELECT COUNT(*) as total FROM vendedores WHERE cpf = %s"
            parametros = (cpf,)

        resultado = self.conexao.executar_query(query, parametros)
        return resultado[0]['total'] > 0 if resultado else False

    def _converter_para_vendedores(self, resultados: List[Dict]) -> List[Vendedor]:
        vendedores = []
        if resultados:
            for resultado in resultados:
                vendedor = Vendedor(
                    codigo=resultado['codigo'],
                    nome=resultado['nome'],
                    cpf=resultado['cpf'],
                    email=resultado.get('email', ''),
                    telefone=resultado.get('telefone', '')
                )
                vendedores.append(vendedor)
        return vendedores


class GerenciadorVendas:
    def __init__(self, conexao: ConexaoBD):
        self.conexao = conexao
        self.gerenciador_produtos = GerenciadorProdutos(conexao)
        self.gerenciador_clientes = GerenciadorClientes(conexao)

    def inserir(self, venda: Venda) -> Optional[int]:
        try:
            self.conexao.iniciar_transacao()

            query_venda = """
                INSERT INTO vendas (codigo_cliente, codigo_vendedor, data_venda, forma_pagamento, status_pagamento, desconto_total, status)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            parametros_venda = (
                venda.cliente.codigo if venda.cliente else None,
                venda.vendedor.codigo if venda.vendedor else None,
                venda.data_venda,
                venda.forma_pagamento,
                venda.status_pagamento,
                venda.desconto_total,
                venda.status
            )

            codigo_venda = self.conexao.executar_insert(query_venda, parametros_venda)
            if not codigo_venda:
                self.conexao.reverter_transacao()
                return None

            venda.codigo = codigo_venda

            for item in venda.itens:
                query_item = """
                    INSERT INTO itens_venda (codigo_venda, codigo_produto, quantidade, preco_unitario)
                    VALUES (%s, %s, %s, %s)
                """
                parametros_item = (
                    codigo_venda,
                    item.produto.codigo,
                    item.quantidade,
                    item.preco_unitario
                )
                self.conexao.executar_insert(query_item, parametros_item)

                self.gerenciador_produtos.atualizar_estoque(
                    item.produto.codigo,
                    item.quantidade,
                    "remover"
                )

            self.conexao.confirmar_transacao()
            return codigo_venda

        except Exception as e:
            self.conexao.reverter_transacao()
            print(f"Erro ao inserir venda: {e}")
            return None

    def exibir_um(self, codigo: int) -> Optional[Dict]:
        query_venda = """
            SELECT v.*, c.nome as nome_cliente, ve.nome as nome_vendedor
            FROM vendas v
            LEFT JOIN clientes c ON v.codigo_cliente = c.codigo
            LEFT JOIN vendedores ve ON v.codigo_vendedor = ve.codigo
            WHERE v.codigo = %s
        """
        parametros = (codigo,)

        resultado_venda = self.conexao.executar_query(query_venda, parametros)
        if not resultado_venda:
            return None

        venda_dict = resultado_venda[0]

        query_itens = """
            SELECT iv.*, p.nome as nome_produto
            FROM itens_venda iv
            JOIN produtos p ON iv.codigo_produto = p.codigo
            WHERE iv.codigo_venda = %s
        """

        itens = self.conexao.executar_query(query_itens, parametros)
        venda_dict['itens'] = itens

        return venda_dict

    def listar_todos(self) -> List[Dict]:
        query = """
            SELECT v.*, c.nome as nome_cliente, ve.nome as nome_vendedor,
                   (SELECT SUM(iv.quantidade * iv.preco_unitario)
                    FROM itens_venda iv
                    WHERE iv.codigo_venda = v.codigo) as total
            FROM vendas v
            LEFT JOIN clientes c ON v.codigo_cliente = c.codigo
            LEFT JOIN vendedores ve ON v.codigo_vendedor = ve.codigo
            ORDER BY v.data_venda DESC
        """

        return self.conexao.executar_query(query)

    def buscar_por_cliente(self, codigo_cliente: int) -> List[Dict]:
        query = """
            SELECT v.*, ve.nome as nome_vendedor,
                   (SELECT SUM(iv.quantidade * iv.preco_unitario)
                    FROM itens_venda iv
                    WHERE iv.codigo_venda = v.codigo) as total
            FROM vendas v
            LEFT JOIN vendedores ve ON v.codigo_vendedor = ve.codigo
            WHERE v.codigo_cliente = %s
            ORDER BY v.data_venda DESC
        """
        parametros = (codigo_cliente,)

        return self.conexao.executar_query(query, parametros)

    def buscar_por_periodo(self, data_inicio: datetime, data_fim: datetime) -> List[Dict]:
        query = """
            SELECT v.*, c.nome as nome_cliente, ve.nome as nome_vendedor,
                   (SELECT SUM(iv.quantidade * iv.preco_unitario)
                    FROM itens_venda iv
                    WHERE iv.codigo_venda = v.codigo) as total
            FROM vendas v
            LEFT JOIN clientes c ON v.codigo_cliente = c.codigo
            LEFT JOIN vendedores ve ON v.codigo_vendedor = ve.codigo
            WHERE v.data_venda BETWEEN %s AND %s
            ORDER BY v.data_venda DESC
        """
        parametros = (data_inicio, data_fim)

        return self.conexao.executar_query(query, parametros)

    def cancelar_venda(self, codigo: int) -> bool:
        try:
            self.conexao.iniciar_transacao()

            venda = self.exibir_um(codigo)
            if not venda or venda['status'] == 'cancelada':
                self.conexao.reverter_transacao()
                return False

            for item in venda['itens']:
                self.gerenciador_produtos.atualizar_estoque(
                    item['codigo_produto'],
                    item['quantidade'],
                    "adicionar"
                )

            query = "UPDATE vendas SET status = 'cancelada' WHERE codigo = %s"
            parametros = (codigo,)
            self.conexao.executar_update(query, parametros)

            self.conexao.confirmar_transacao()
            return True

        except Exception as e:
            self.conexao.reverter_transacao()
            print(f"Erro ao cancelar venda: {e}")
            return False

    def obter_total_vendas_dia(self, data: datetime) -> Dict[str, Any]:
        query = """
            SELECT COUNT(*) as quantidade_vendas,
                   COALESCE(SUM(
                       (SELECT SUM(iv.quantidade * iv.preco_unitario)
                        FROM itens_venda iv
                        WHERE iv.codigo_venda = v.codigo)
                   ), 0) as total_vendido
            FROM vendas v
            WHERE DATE(v.data_venda) = DATE(%s) AND v.status = 'concluida'
        """
        parametros = (data,)

        resultado = self.conexao.executar_query(query, parametros)
        return resultado[0] if resultado else {'quantidade_vendas': 0, 'total_vendido': 0}

    def obter_relatorio_mensal_vendedores(self, mes: int, ano: int) -> List[Dict]:
        query = "CALL sp_relatorio_mensal_vendedor(%s, %s)"
        parametros = (mes, ano)

        try:
            if not self.conexao.conexao or not self.conexao.conexao.is_connected():
                self.conexao.conectar()

            self.conexao.cursor.execute(query, parametros)
            resultados = self.conexao.cursor.fetchall()

            # Consumir resultados restantes (necessário para CALL com mysql.connector)
            try:
                while self.conexao.cursor.nextset():
                    pass
            except Exception:
                pass

            return resultados if resultados else []
        except Exception as e:
            print(f"Erro ao obter relatório mensal: {e}")
            return []
