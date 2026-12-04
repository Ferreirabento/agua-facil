from collections import defaultdict
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
import sqlite3

from . import db


class ValidationError(Exception):
    pass


def money_to_cents(raw_value):
    """Converte valores decimais digitados em reais para centavos, sem float."""
    value = (raw_value or "").strip().replace("R$", "").replace(" ", "")
    if not value:
        raise ValidationError("Informe o preço de venda.")
    # Aceita tanto 12,50 quanto 12.50. Para formato brasileiro, remove pontos de milhar.
    if "," in value:
        value = value.replace(".", "").replace(",", ".")
    try:
        amount = Decimal(value).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    except (InvalidOperation, ValueError):
        raise ValidationError("Informe um preço válido.")
    if not amount.is_finite():
        raise ValidationError("Informe um preço válido.")
    if amount < 0:
        raise ValidationError("O preço não pode ser negativo.")
    if amount > Decimal("92233720368547758.07"):
        raise ValidationError("O preço informado ultrapassa o limite permitido.")
    return int(amount * 100)


def positive_or_zero_int(raw_value, label):
    value = (raw_value or "").strip()
    try:
        parsed = int(value, 10)
    except (TypeError, ValueError):
        raise ValidationError(f"{label} deve ser um número inteiro igual ou maior que zero.")
    if parsed < 0:
        raise ValidationError(f"{label} deve ser um número inteiro igual ou maior que zero.")
    return parsed


def read_order_lines(form):
    product_ids = form.getlist("produto_id")
    quantities = form.getlist("quantidade")
    preview_prices = form.getlist("preco_unitario_centavos")
    preview_names = form.getlist("produto_nome_preview")
    if len(product_ids) != len(quantities):
        raise ValidationError("Confira os produtos e as quantidades informadas.")
    if preview_prices and len(preview_prices) != len(product_ids):
        raise ValidationError("Não foi possível conferir os preços. Revise o pedido.")
    if preview_names and len(preview_names) != len(product_ids):
        raise ValidationError("Não foi possível conferir os produtos. Revise o pedido.")

    lines = []
    for index, (raw_product_id, raw_quantity) in enumerate(zip(product_ids, quantities)):
        product_id = (raw_product_id or "").strip()
        quantity_text = (raw_quantity or "").strip()
        if not product_id and not quantity_text:
            continue
        if not product_id:
            raise ValidationError(f"Selecione o produto da linha {index + 1}.")
        try:
            parsed_product_id = int(product_id, 10)
            parsed_quantity = int(quantity_text, 10)
        except (TypeError, ValueError):
            raise ValidationError(f"Confira o produto e a quantidade da linha {index + 1}.")
        if parsed_product_id < 1:
            raise ValidationError(f"O produto da linha {index + 1} é inválido.")
        if parsed_quantity <= 0:
            raise ValidationError(f"A quantidade da linha {index + 1} deve ser um número inteiro maior que zero.")
        expected_price = None
        if preview_prices:
            raw_price = (preview_prices[index] or "").strip()
            try:
                expected_price = int(raw_price, 10)
            except (TypeError, ValueError):
                raise ValidationError("Não foi possível conferir os preços. Revise o pedido.")
            if expected_price < 0:
                raise ValidationError("Não foi possível conferir os preços. Revise o pedido.")
        expected_name = preview_names[index] if preview_names else None
        lines.append({
            "produto_id": parsed_product_id,
            "quantidade": parsed_quantity,
            "preco_preview": expected_price,
            "nome_preview": expected_name,
        })

    if not lines:
        raise ValidationError("Adicione pelo menos um produto ao pedido.")
    return lines


def prepare_order(db_conn, cliente_id, raw_lines):
    try:
        parsed_customer_id = int(str(cliente_id or ""), 10)
    except (TypeError, ValueError):
        raise ValidationError("Selecione um cliente válido.")
    if parsed_customer_id < 1:
        raise ValidationError("Selecione um cliente válido.")
    cliente = db_conn.execute(
        "SELECT id, nome, telefone FROM clientes WHERE id = ? AND ativo = 1",
        (parsed_customer_id,),
    ).fetchone()
    if cliente is None:
        raise ValidationError("Selecione um cliente válido e ativo.")

    totals = defaultdict(int)
    products = {}
    for line in raw_lines:
        product = db_conn.execute(
            "SELECT id, nome, preco_centavos, estoque, ativo FROM produtos WHERE id = ?",
            (line["produto_id"],),
        ).fetchone()
        if product is None:
            raise ValidationError(f"O produto de código {line['produto_id']} não foi encontrado.")
        if not product["ativo"]:
            raise ValidationError(f"O produto {product['nome']} está inativo e não pode ser incluído em novos pedidos.")
        totals[product["id"]] += line["quantidade"]
        products[product["id"]] = product

    for product_id, requested in totals.items():
        product = products[product_id]
        if requested > product["estoque"]:
            raise ValidationError(
                f"Estoque insuficiente para {product['nome']}. Disponível: {product['estoque']}; solicitado: {requested}."
            )

    prepared_lines = []
    total_cents = 0
    for line in raw_lines:
        product = products[line["produto_id"]]
        subtotal = line["quantidade"] * product["preco_centavos"]
        prepared_lines.append({
            "produto_id": product["id"],
            "produto_nome": product["nome"],
            "quantidade": line["quantidade"],
            "preco_centavos": product["preco_centavos"],
            "subtotal_centavos": subtotal,
            "preco_preview": line.get("preco_preview"),
            "produto_nome_preview": line.get("nome_preview"),
        })
        total_cents += subtotal

    return cliente, prepared_lines, total_cents, dict(totals), products


def persist_order(db_conn, cliente, prepared_lines, total_cents, totals, products):
    """Grava pedido, itens e baixa de estoque em uma única transação."""
    db_conn.execute("BEGIN IMMEDIATE")
    try:
        # Revalida cliente, produtos e estoque dentro da transação de escrita.
        current_customer = db_conn.execute(
            "SELECT id, nome, telefone FROM clientes WHERE id = ? AND ativo = 1", (cliente["id"],)
        ).fetchone()
        if current_customer is None:
            raise ValidationError("O cliente deixou de estar disponível. Selecione outro cliente.")
        if current_customer["nome"] != cliente["nome"] or current_customer["telefone"] != cliente["telefone"]:
            raise ValidationError("Os dados do cliente mudaram durante a conferência. Revise o pedido e confirme novamente.")

        current_products = {}
        for product_id, requested in totals.items():
            product = db_conn.execute(
                "SELECT id, nome, preco_centavos, estoque, ativo FROM produtos WHERE id = ?",
                (product_id,),
            ).fetchone()
            if product is None:
                raise ValidationError(f"O produto de código {product_id} não foi encontrado. Revise o pedido.")
            if not product["ativo"]:
                raise ValidationError(f"O produto {product['nome']} foi desativado. Revise o pedido.")
            if requested > product["estoque"]:
                raise ValidationError(
                    f"Estoque insuficiente para {product['nome']}. Disponível: {product['estoque']}; solicitado: {requested}."
                )
            current_products[product_id] = product

        # Se o preço mudou desde a conferência, não efetiva com valor não apresentado.
        for line in prepared_lines:
            current_price = current_products[line["produto_id"]]["preco_centavos"]
            current_name = current_products[line["produto_id"]]["nome"]
            if line["preco_centavos"] != current_price or line["produto_nome"] != current_name:
                raise ValidationError("Os dados de um produto mudaram desde a conferência. Revise o pedido e confirme novamente.")

        cursor = db_conn.execute(
            """INSERT INTO pedidos
               (cliente_id, cliente_nome_snapshot, cliente_telefone_snapshot, data_pedido, status, total_centavos)
               VALUES (?, ?, ?, ?, 'Em aberto', ?)""",
            (current_customer["id"], current_customer["nome"], current_customer["telefone"], db.now_iso(), total_cents),
        )
        order_id = cursor.lastrowid

        for line in prepared_lines:
            db_conn.execute(
                """INSERT INTO itens_pedido
                   (pedido_id, produto_id, produto_nome_snapshot, quantidade, preco_unitario_centavos, subtotal_centavos)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (order_id, line["produto_id"], line["produto_nome"], line["quantidade"], line["preco_centavos"], line["subtotal_centavos"]),
            )

        for product_id, requested in totals.items():
            update = db_conn.execute(
                "UPDATE produtos SET estoque = estoque - ? WHERE id = ? AND ativo = 1 AND estoque >= ?",
                (requested, product_id, requested),
            )
            if update.rowcount != 1:
                raise ValidationError("O estoque mudou durante a operação. O pedido não foi concluído; revise e tente novamente.")

        db_conn.commit()
        return order_id
    except Exception:
        db_conn.rollback()
        raise


def change_order_status(db_conn, order_id, new_status):
    if new_status not in db.STATUS_PEDIDO:
        raise ValidationError("Selecione um status válido.")

    db_conn.execute("BEGIN IMMEDIATE")
    try:
        order = db_conn.execute("SELECT id, status FROM pedidos WHERE id = ?", (order_id,)).fetchone()
        if order is None:
            raise ValidationError("Pedido não encontrado.")
        if order["status"] == "Cancelado":
            raise ValidationError("Um pedido cancelado não pode voltar a outro status.")
        if new_status == "Cancelado":
            items = db_conn.execute(
                "SELECT produto_id, SUM(quantidade) AS quantidade FROM itens_pedido WHERE pedido_id = ? GROUP BY produto_id",
                (order_id,),
            ).fetchall()
            for item in items:
                # O cadastro relacionado é preservado; o produto inativo também recebe a devolução.
                db_conn.execute(
                    "UPDATE produtos SET estoque = estoque + ? WHERE id = ?",
                    (item["quantidade"], item["produto_id"]),
                )
            update = db_conn.execute(
                "UPDATE pedidos SET status = 'Cancelado' WHERE id = ? AND status <> 'Cancelado'",
                (order_id,),
            )
            if update.rowcount != 1:
                raise ValidationError("O pedido já foi cancelado. O estoque não foi devolvido novamente.")
        else:
            db_conn.execute("UPDATE pedidos SET status = ? WHERE id = ?", (new_status, order_id))
        db_conn.commit()
    except Exception:
        db_conn.rollback()
        raise
