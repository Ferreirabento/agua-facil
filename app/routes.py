from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
import sqlite3

from . import db
from .services import (
    ValidationError,
    change_order_status,
    money_to_cents,
    persist_order,
    positive_or_zero_int,
    prepare_order,
    read_order_lines,
)

bp = Blueprint("main", __name__)


def _product_form_values(form):
    nome = (form.get("nome") or "").strip()
    if not nome:
        raise ValidationError("Informe o nome do produto.")
    if len(nome) > 120:
        raise ValidationError("O nome do produto deve ter até 120 caracteres.")
    return {
        "nome": nome,
        "preco_centavos": money_to_cents(form.get("preco")),
        "estoque": positive_or_zero_int(form.get("estoque"), "Estoque"),
        "estoque_minimo": positive_or_zero_int(form.get("estoque_minimo"), "Estoque mínimo"),
    }


def _client_form_values(form):
    nome = (form.get("nome") or "").strip()
    telefone = (form.get("telefone") or "").strip()
    if not nome:
        raise ValidationError("Informe o nome do cliente.")
    if not telefone:
        raise ValidationError("Informe o telefone do cliente.")
    if len(nome) > 120 or len(telefone) > 40:
        raise ValidationError("Confira o tamanho do nome e do telefone.")
    return {"nome": nome, "telefone": telefone}


def _order_form_context(cliente_id=None, line_values=None, errors=None):
    connection = db.get_db()
    clientes = connection.execute(
        "SELECT id, nome, telefone FROM clientes WHERE ativo = 1 ORDER BY nome COLLATE NOCASE"
    ).fetchall()
    produtos = connection.execute(
        "SELECT id, nome, preco_centavos, estoque FROM produtos WHERE ativo = 1 ORDER BY nome COLLATE NOCASE"
    ).fetchall()
    return render_template(
        "pedidos/novo.html",
        clientes=clientes,
        produtos=produtos,
        cliente_id=str(cliente_id or ""),
        line_values=line_values or [{"produto_id": "", "quantidade": ""}],
        errors=errors or [],
    )


def _render_review(cliente, lines, total, notice=None, errors=None):
    return render_template(
        "pedidos/revisar.html",
        cliente=cliente,
        linhas=lines,
        total_centavos=total,
        notice=notice,
        errors=errors or [],
    )


@bp.get("/")
def inicio():
    return render_template("inicio.html")


# PRODUTOS -------------------------------------------------------------------
@bp.get("/produtos")
def listar_produtos():
    connection = db.get_db()
    try:
        page = max(1, int(request.args.get("page", "1")))
    except ValueError:
        page = 1
    per_page = 30
    total = connection.execute("SELECT COUNT(*) FROM produtos").fetchone()[0]
    total_pages = max(1, (total + per_page - 1) // per_page)
    page = min(page, total_pages)
    produtos = connection.execute(
        "SELECT * FROM produtos ORDER BY ativo DESC, nome COLLATE NOCASE LIMIT ? OFFSET ?",
        (per_page, (page - 1) * per_page),
    ).fetchall()
    return render_template("produtos/listar.html", produtos=produtos, page=page, total_pages=total_pages, total=total)


@bp.route("/produtos/novo", methods=["GET", "POST"])
def novo_produto():
    if request.method == "POST":
        try:
            values = _product_form_values(request.form)
            connection = db.get_db()
            connection.execute(
                """INSERT INTO produtos (nome, preco_centavos, estoque, estoque_minimo, ativo, criado_em)
                   VALUES (?, ?, ?, ?, 1, ?)""",
                (values["nome"], values["preco_centavos"], values["estoque"], values["estoque_minimo"], db.now_iso()),
            )
            connection.commit()
            flash("Produto cadastrado com sucesso.", "success")
            return redirect(url_for("main.listar_produtos"))
        except ValidationError as error:
            flash(str(error), "error")
        except sqlite3.Error:
            db.get_db().rollback()
            flash("Não foi possível cadastrar o produto. Nenhuma alteração foi confirmada.", "error")
    return render_template("produtos/formulario.html", produto=None, titulo="Novo produto")


@bp.route("/produtos/<int:produto_id>/editar", methods=["GET", "POST"])
def editar_produto(produto_id):
    connection = db.get_db()
    produto = connection.execute("SELECT * FROM produtos WHERE id = ?", (produto_id,)).fetchone()
    if produto is None:
        abort(404)
    if request.method == "POST":
        try:
            values = _product_form_values(request.form)
            connection.execute(
                "UPDATE produtos SET nome = ?, preco_centavos = ?, estoque = ?, estoque_minimo = ? WHERE id = ?",
                (values["nome"], values["preco_centavos"], values["estoque"], values["estoque_minimo"], produto_id),
            )
            connection.commit()
            flash("Produto atualizado. Os pedidos anteriores mantêm seus dados históricos.", "success")
            return redirect(url_for("main.listar_produtos"))
        except ValidationError as error:
            flash(str(error), "error")
        except sqlite3.Error:
            connection.rollback()
            flash("Não foi possível atualizar o produto. Nenhuma alteração foi confirmada.", "error")
        produto = connection.execute("SELECT * FROM produtos WHERE id = ?", (produto_id,)).fetchone()
    return render_template("produtos/formulario.html", produto=produto, titulo="Editar produto")


@bp.post("/produtos/<int:produto_id>/desativar")
def desativar_produto(produto_id):
    connection = db.get_db()
    product = connection.execute("SELECT id, ativo FROM produtos WHERE id = ?", (produto_id,)).fetchone()
    if product is None:
        abort(404)
    if not product["ativo"]:
        flash("Este produto já está inativo.", "info")
    else:
        connection.execute("UPDATE produtos SET ativo = 0 WHERE id = ?", (produto_id,))
        connection.commit()
        flash("Produto desativado. O histórico dos pedidos foi preservado.", "success")
    return redirect(url_for("main.listar_produtos"))


# CLIENTES -------------------------------------------------------------------
@bp.get("/clientes")
def listar_clientes():
    termo = (request.args.get("q") or "").strip()[:100]
    connection = db.get_db()
    try:
        page = max(1, int(request.args.get("page", "1")))
    except ValueError:
        page = 1
    per_page = 30
    if termo:
        where = "WHERE nome LIKE ? OR telefone LIKE ?"
        parameters = (f"%{termo}%", f"%{termo}%")
        total = connection.execute(f"SELECT COUNT(*) FROM clientes {where}", parameters).fetchone()[0]
        total_pages = max(1, (total + per_page - 1) // per_page)
        page = min(page, total_pages)
        clientes = connection.execute(
            f"SELECT * FROM clientes {where} ORDER BY ativo DESC, nome COLLATE NOCASE LIMIT ? OFFSET ?",
            (*parameters, per_page, (page - 1) * per_page),
        ).fetchall()
    else:
        total = connection.execute("SELECT COUNT(*) FROM clientes").fetchone()[0]
        total_pages = max(1, (total + per_page - 1) // per_page)
        page = min(page, total_pages)
        clientes = connection.execute(
            "SELECT * FROM clientes ORDER BY ativo DESC, nome COLLATE NOCASE LIMIT ? OFFSET ?",
            (per_page, (page - 1) * per_page),
        ).fetchall()
    return render_template("clientes/listar.html", clientes=clientes, termo=termo, page=page, total_pages=total_pages, total=total)


@bp.route("/clientes/novo", methods=["GET", "POST"])
def novo_cliente():
    if request.method == "POST":
        try:
            values = _client_form_values(request.form)
            connection = db.get_db()
            connection.execute(
                "INSERT INTO clientes (nome, telefone, ativo, criado_em) VALUES (?, ?, 1, ?)",
                (values["nome"], values["telefone"], db.now_iso()),
            )
            connection.commit()
            flash("Cliente cadastrado com sucesso.", "success")
            return redirect(url_for("main.listar_clientes"))
        except ValidationError as error:
            flash(str(error), "error")
        except sqlite3.Error:
            db.get_db().rollback()
            flash("Não foi possível cadastrar o cliente. Nenhuma alteração foi confirmada.", "error")
    return render_template("clientes/formulario.html", cliente=None, titulo="Novo cliente")


@bp.route("/clientes/<int:cliente_id>/editar", methods=["GET", "POST"])
def editar_cliente(cliente_id):
    connection = db.get_db()
    cliente = connection.execute("SELECT * FROM clientes WHERE id = ?", (cliente_id,)).fetchone()
    if cliente is None:
        abort(404)
    if request.method == "POST":
        try:
            values = _client_form_values(request.form)
            connection.execute(
                "UPDATE clientes SET nome = ?, telefone = ? WHERE id = ?",
                (values["nome"], values["telefone"], cliente_id),
            )
            connection.commit()
            flash("Cliente atualizado. Os pedidos anteriores mantêm os dados históricos.", "success")
            return redirect(url_for("main.listar_clientes"))
        except ValidationError as error:
            flash(str(error), "error")
        except sqlite3.Error:
            connection.rollback()
            flash("Não foi possível atualizar o cliente. Nenhuma alteração foi confirmada.", "error")
        cliente = connection.execute("SELECT * FROM clientes WHERE id = ?", (cliente_id,)).fetchone()
    return render_template("clientes/formulario.html", cliente=cliente, titulo="Editar cliente")


@bp.post("/clientes/<int:cliente_id>/desativar")
def desativar_cliente(cliente_id):
    connection = db.get_db()
    customer = connection.execute("SELECT id, ativo FROM clientes WHERE id = ?", (cliente_id,)).fetchone()
    if customer is None:
        abort(404)
    if not customer["ativo"]:
        flash("Este cliente já está inativo.", "info")
    else:
        connection.execute("UPDATE clientes SET ativo = 0 WHERE id = ?", (cliente_id,))
        connection.commit()
        flash("Cliente desativado. O histórico dos pedidos foi preservado.", "success")
    return redirect(url_for("main.listar_clientes"))


# PEDIDOS --------------------------------------------------------------------
@bp.get("/pedidos")
def listar_pedidos():
    connection = db.get_db()
    try:
        page = max(1, int(request.args.get("page", "1")))
    except ValueError:
        page = 1
    per_page = 25
    total = connection.execute("SELECT COUNT(*) FROM pedidos").fetchone()[0]
    total_pages = max(1, (total + per_page - 1) // per_page)
    page = min(page, total_pages)
    pedidos = connection.execute(
        """SELECT p.*,
                  COALESCE((SELECT SUM(i.subtotal_centavos) FROM itens_pedido i WHERE i.pedido_id = p.id), 0) AS total_itens
           FROM pedidos p ORDER BY p.id DESC LIMIT ? OFFSET ?""",
        (per_page, (page - 1) * per_page),
    ).fetchall()
    return render_template("pedidos/listar.html", pedidos=pedidos, page=page, total_pages=total_pages, total=total)


@bp.route("/pedidos/novo", methods=["GET", "POST"])
def novo_pedido():
    if request.method == "GET":
        return _order_form_context()
    cliente_id = request.form.get("cliente_id")
    line_values = list(zip(request.form.getlist("produto_id"), request.form.getlist("quantidade")))
    line_values = [{"produto_id": p, "quantidade": q} for p, q in line_values] or [{"produto_id": "", "quantidade": ""}]

    # A inclusão e a remoção de linhas são processadas no servidor, sem JavaScript de negócio.
    if request.form.get("acao") == "adicionar_linha":
        line_values.append({"produto_id": "", "quantidade": ""})
        return _order_form_context(cliente_id=cliente_id, line_values=line_values)
    if request.form.get("remover_linha") is not None:
        try:
            index_to_remove = int(request.form.get("remover_linha"))
            if 0 <= index_to_remove < len(line_values) and len(line_values) > 1:
                line_values.pop(index_to_remove)
        except ValueError:
            pass
        return _order_form_context(cliente_id=cliente_id, line_values=line_values)

    try:
        raw_lines = read_order_lines(request.form)
        cliente, lines, total, _totals, _products = prepare_order(db.get_db(), cliente_id, raw_lines)
        return _render_review(cliente, lines, total)
    except ValidationError as error:
        return _order_form_context(cliente_id=cliente_id, line_values=line_values, errors=[str(error)]), 400


@bp.post("/pedidos/confirmar")
def confirmar_pedido():
    cliente_id = request.form.get("cliente_id")
    try:
        raw_lines = read_order_lines(request.form)
        connection = db.get_db()
        cliente, lines, total, totals, products = prepare_order(connection, cliente_id, raw_lines)

        # A revisão deve sempre refletir o preço que será usado na venda.
        price_changed = any(
            line.get("preco_preview") is not None and line["preco_preview"] != line["preco_centavos"]
            for line in lines
        )
        product_name_changed = any(
            line.get("produto_nome_preview") is not None and line["produto_nome_preview"] != line["produto_nome"]
            for line in lines
        )
        customer_changed = (
            request.form.get("cliente_nome_preview") is not None
            and (
                request.form.get("cliente_nome_preview") != cliente["nome"]
                or request.form.get("cliente_telefone_preview") != cliente["telefone"]
            )
        )
        if price_changed or product_name_changed or customer_changed:
            return _render_review(
                cliente, lines, total,
                notice="Os dados do cliente ou de um produto mudaram desde a última conferência. Confira as informações atualizadas e confirme novamente.",
            )

        order_id = persist_order(connection, cliente, lines, total, totals, products)
        flash(f"Pedido #{order_id} registrado. O estoque foi atualizado.", "success")
        return redirect(url_for("main.detalhar_pedido", pedido_id=order_id))
    except ValidationError as error:
        # Não houve gravação parcial: persist_order reverte qualquer falha transacional.
        flash(f"Pedido não concluído: {error}", "error")
        return redirect(url_for("main.novo_pedido"))
    except sqlite3.Error:
        db.get_db().rollback()
        flash("Pedido não concluído. Nenhum pedido parcial ou baixa parcial de estoque foi mantido.", "error")
        return redirect(url_for("main.novo_pedido"))


@bp.get("/pedidos/<int:pedido_id>")
def detalhar_pedido(pedido_id):
    connection = db.get_db()
    pedido = connection.execute("SELECT * FROM pedidos WHERE id = ?", (pedido_id,)).fetchone()
    if pedido is None:
        abort(404)
    itens = connection.execute(
        "SELECT * FROM itens_pedido WHERE pedido_id = ? ORDER BY id", (pedido_id,)
    ).fetchall()
    return render_template("pedidos/detalhe.html", pedido=pedido, itens=itens)


@bp.post("/pedidos/<int:pedido_id>/status")
def atualizar_status_pedido(pedido_id):
    new_status = request.form.get("status")
    try:
        change_order_status(db.get_db(), pedido_id, new_status)
        if new_status == "Cancelado":
            flash(f"Pedido #{pedido_id} cancelado. As quantidades foram devolvidas ao estoque uma única vez.", "success")
        else:
            flash(f"Status do pedido #{pedido_id} atualizado para {new_status}.", "success")
    except ValidationError as error:
        flash(str(error), "error")
    except sqlite3.Error:
        db.get_db().rollback()
        flash("Não foi possível atualizar o pedido. Nenhuma alteração foi confirmada.", "error")
    return redirect(url_for("main.listar_pedidos"))
