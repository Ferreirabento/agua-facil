import pytest

from app import create_app


@pytest.fixture()
def app(tmp_path):
    application = create_app({
        "TESTING": True,
        "SECRET_KEY": "test-secret",
        "DATABASE": str(tmp_path / "agua_facil_test.sqlite3"),
    })
    yield application


@pytest.fixture()
def client(app):
    return app.test_client()


def seed_basic_data(app, estoque=10, preco_centavos=1200):
    from app import db
    with app.app_context():
        connection = db.get_db()
        connection.execute(
            "INSERT INTO clientes (nome, telefone, ativo, criado_em) VALUES (?, ?, 1, ?)",
            ("Ana Cliente", "91999990000", db.now_iso()),
        )
        connection.execute(
            """INSERT INTO produtos (nome, preco_centavos, estoque, estoque_minimo, ativo, criado_em)
               VALUES (?, ?, ?, ?, 1, ?)""",
            ("Garrafão 20 L", preco_centavos, estoque, 2, db.now_iso()),
        )
        connection.commit()


def make_order(client, quantity="2", preview_price="1200"):
    preview = client.post("/pedidos/novo", data={
        "cliente_id": "1",
        "produto_id": ["1"],
        "quantidade": [quantity],
    })
    assert preview.status_code == 200
    assert b"Confira seu pedido" in preview.data
    return client.post("/pedidos/confirmar", data={
        "cliente_id": "1",
        "produto_id": ["1"],
        "quantidade": [quantity],
        "preco_unitario_centavos": [preview_price],
    })


def test_order_success_decreases_stock_and_preserves_sale_price(app, client):
    seed_basic_data(app, estoque=8, preco_centavos=1250)
    preview = client.post("/pedidos/novo", data={
        "cliente_id": "1", "produto_id": ["1"], "quantidade": ["3"],
    })
    assert preview.status_code == 200
    assert b"R$ 37,50" in preview.data

    response = client.post("/pedidos/confirmar", data={
        "cliente_id": "1", "produto_id": ["1"], "quantidade": ["3"],
        "preco_unitario_centavos": ["1250"],
    })
    assert response.status_code == 302

    from app import db
    with app.app_context():
        connection = db.get_db()
        product = connection.execute("SELECT estoque FROM produtos WHERE id = 1").fetchone()
        order = connection.execute("SELECT * FROM pedidos WHERE id = 1").fetchone()
        item = connection.execute("SELECT * FROM itens_pedido WHERE pedido_id = 1").fetchone()
    assert product["estoque"] == 5
    assert order["status"] == "Em aberto"
    assert order["total_centavos"] == 3750
    assert item["preco_unitario_centavos"] == 1250
    assert item["subtotal_centavos"] == 3750


def test_duplicate_product_lines_are_summed_for_stock_validation(app, client):
    seed_basic_data(app, estoque=5)
    response = client.post("/pedidos/novo", data={
        "cliente_id": "1", "produto_id": ["1", "1"], "quantidade": ["3", "3"],
    })
    assert response.status_code == 400
    assert b"Estoque insuficiente" in response.data

    from app import db
    with app.app_context():
        connection = db.get_db()
        assert connection.execute("SELECT COUNT(*) FROM pedidos").fetchone()[0] == 0
        assert connection.execute("SELECT estoque FROM produtos WHERE id = 1").fetchone()[0] == 5


def test_invalid_quantity_is_rejected_without_writing(app, client):
    seed_basic_data(app)
    for invalid in ("0", "-1", "1.5", "abc"):
        response = client.post("/pedidos/novo", data={
            "cliente_id": "1", "produto_id": ["1"], "quantidade": [invalid],
        })
        assert response.status_code == 400
    from app import db
    with app.app_context():
        connection = db.get_db()
        assert connection.execute("SELECT COUNT(*) FROM pedidos").fetchone()[0] == 0
        assert connection.execute("SELECT estoque FROM produtos WHERE id = 1").fetchone()[0] == 10


def test_cancel_restocks_once_and_is_terminal(app, client):
    seed_basic_data(app, estoque=10)
    assert make_order(client, quantity="4").status_code == 302

    response = client.post("/pedidos/1/status", data={"status": "Cancelado"})
    assert response.status_code == 302
    from app import db
    with app.app_context():
        connection = db.get_db()
        assert connection.execute("SELECT estoque FROM produtos WHERE id = 1").fetchone()[0] == 10
        assert connection.execute("SELECT status FROM pedidos WHERE id = 1").fetchone()[0] == "Cancelado"

    # Segunda tentativa não altera o estoque novamente.
    client.post("/pedidos/1/status", data={"status": "Cancelado"})
    with app.app_context():
        connection = db.get_db()
        assert connection.execute("SELECT estoque FROM produtos WHERE id = 1").fetchone()[0] == 10

    # Pedido cancelado não retorna a outro status.
    client.post("/pedidos/1/status", data={"status": "Entregue"})
    with app.app_context():
        connection = db.get_db()
        assert connection.execute("SELECT status FROM pedidos WHERE id = 1").fetchone()[0] == "Cancelado"


def test_delivered_order_can_be_corrected_to_another_non_cancelled_status(app, client):
    seed_basic_data(app)
    make_order(client)
    client.post("/pedidos/1/status", data={"status": "Entregue"})
    client.post("/pedidos/1/status", data={"status": "Em preparação"})
    from app import db
    with app.app_context():
        connection = db.get_db()
        status = connection.execute("SELECT status FROM pedidos WHERE id = 1").fetchone()[0]
    assert status == "Em preparação"


def test_customer_and_product_edits_do_not_rewrite_order_history(app, client):
    seed_basic_data(app, preco_centavos=1500)
    make_order(client, quantity="2", preview_price="1500")

    # Simula a edição pelos endpoints; a confirmação é feita no navegador via janela confirm().
    client.post("/clientes/1/editar", data={"nome": "Ana Atualizada", "telefone": "91000000000"})
    client.post("/produtos/1/editar", data={
        "nome": "Garrafão Novo", "preco": "20,00", "estoque": "8", "estoque_minimo": "2",
    })
    detail = client.get("/pedidos/1")
    assert b"Ana Cliente" in detail.data
    assert b"Garraf\xc3\xa3o 20 L" in detail.data
    assert b"R$ 15,00" in detail.data


def test_customer_search_by_name_or_phone(app, client):
    seed_basic_data(app)
    assert b"Ana Cliente" in client.get("/clientes?q=Ana").data
    assert b"Ana Cliente" in client.get("/clientes?q=999990000").data


def test_accesses_are_recorded(app, client):
    client.get("/")
    from app import db
    with app.app_context():
        connection = db.get_db()
        count = connection.execute("SELECT COUNT(*) FROM acessos WHERE caminho = '/' AND metodo = 'GET'").fetchone()[0]
    assert count >= 1


def test_price_change_after_review_requires_new_confirmation(app, client):
    seed_basic_data(app, preco_centavos=1200)
    preview = client.post("/pedidos/novo", data={
        "cliente_id": "1", "produto_id": ["1"], "quantidade": ["1"],
    })
    assert preview.status_code == 200
    from app import db
    with app.app_context():
        connection = db.get_db()
        connection.execute("UPDATE produtos SET preco_centavos = 1400 WHERE id = 1")
        connection.commit()
    response = client.post("/pedidos/confirmar", data={
        "cliente_id": "1", "produto_id": ["1"], "quantidade": ["1"],
        "preco_unitario_centavos": ["1200"],
    })
    assert response.status_code == 200
    assert b"R$ 14,00" in response.data
    assert b"mudaram desde a " in response.data
    with app.app_context():
        connection = db.get_db()
        assert connection.execute("SELECT COUNT(*) FROM pedidos").fetchone()[0] == 0


def test_inactive_customer_cannot_create_order(app, client):
    seed_basic_data(app)
    from app import db
    with app.app_context():
        connection = db.get_db()
        connection.execute("UPDATE clientes SET ativo = 0 WHERE id = 1")
        connection.commit()
    response = client.post("/pedidos/novo", data={
        "cliente_id": "1", "produto_id": ["1"], "quantidade": ["1"],
    })
    assert response.status_code == 400
    assert b"cliente v\xc3\xa1lido" in response.data


def test_failure_during_item_insert_rolls_back_order_items_and_stock(app, client):
    seed_basic_data(app, estoque=10)
    preview = client.post("/pedidos/novo", data={
        "cliente_id": "1", "produto_id": ["1", "1"], "quantidade": ["1", "2"],
    })
    assert preview.status_code == 200

    from app import db
    with app.app_context():
        connection = db.get_db()
        connection.execute("""CREATE TRIGGER fail_second_item
            BEFORE INSERT ON itens_pedido WHEN NEW.quantidade = 2
            BEGIN SELECT RAISE(ABORT, 'falha simulada'); END""")
        connection.commit()

    response = client.post("/pedidos/confirmar", data={
        "cliente_id": "1", "produto_id": ["1", "1"], "quantidade": ["1", "2"],
        "preco_unitario_centavos": ["1200", "1200"],
    })
    assert response.status_code == 302
    with app.app_context():
        connection = db.get_db()
        assert connection.execute("SELECT COUNT(*) FROM pedidos").fetchone()[0] == 0
        assert connection.execute("SELECT COUNT(*) FROM itens_pedido").fetchone()[0] == 0
        assert connection.execute("SELECT estoque FROM produtos WHERE id = 1").fetchone()[0] == 10


def test_deactivated_records_remain_identifiable_in_order_history(app, client):
    seed_basic_data(app)
    make_order(client, quantity="1")
    client.post("/clientes/1/desativar")
    client.post("/produtos/1/desativar")

    customer_list = client.get("/clientes")
    product_list = client.get("/produtos")
    order_detail = client.get("/pedidos/1")
    assert b"Inativo" in customer_list.data
    assert b"Inativo" in product_list.data
    assert b"Ana Cliente" in order_detail.data
    assert b"Garraf\xc3\xa3o 20 L" in order_detail.data

    response = client.post("/pedidos/novo", data={
        "cliente_id": "1", "produto_id": ["1"], "quantidade": ["1"],
    })
    assert response.status_code == 400


def test_order_lines_can_be_added_and_removed_by_server_without_client_side_logic(app, client):
    seed_basic_data(app)
    added = client.post("/pedidos/novo", data={
        "cliente_id": "1",
        "produto_id": ["1"],
        "quantidade": ["2"],
        "acao": "adicionar_linha",
    })
    assert added.status_code == 200
    assert added.data.count(b'name="produto_id"') == 2
    assert b'value="2"' in added.data

    removed = client.post("/pedidos/novo", data={
        "cliente_id": "1",
        "produto_id": ["1", "1"],
        "quantidade": ["2", "3"],
        "remover_linha": "0",
    })
    assert removed.status_code == 200
    assert removed.data.count(b'name="produto_id"') == 1
    assert b'value="3"' in removed.data


def test_active_product_with_zero_stock_is_selectable_but_cannot_be_ordered(app, client):
    seed_basic_data(app, estoque=0)
    form = client.get("/pedidos/novo")
    assert b"Garraf\xc3\xa3o 20 L \xc2\xb7 0 dispon\xc3\xadvel" in form.data
    response = client.post("/pedidos/novo", data={
        "cliente_id": "1", "produto_id": ["1"], "quantidade": ["1"],
    })
    assert response.status_code == 400
    assert b"Estoque insuficiente" in response.data


def test_inactive_product_is_identified_as_unavailable(app, client):
    seed_basic_data(app)
    from app import db
    with app.app_context():
        connection = db.get_db()
        connection.execute("UPDATE produtos SET ativo = 0 WHERE id = 1")
        connection.commit()
    response = client.post("/pedidos/novo", data={
        "cliente_id": "1", "produto_id": ["1"], "quantidade": ["1"],
    })
    assert response.status_code == 400
    assert b"Garraf\xc3\xa3o 20 L" in response.data
    assert b"inativo" in response.data
