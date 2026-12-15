from app import create_app


def make_client(tmp_path):
    db_file = tmp_path / 'test_machines.db'
    flask_app = create_app(db_path=str(db_file))
    flask_app.config['TESTING'] = True
    return flask_app.test_client()


def test_index_empty(tmp_path):
    client = make_client(tmp_path)
    resp = client.get('/')
    assert resp.status_code == 200
    assert 'Станков пока нет' in resp.get_data(as_text=True)


def test_create_and_list(tmp_path):
    client = make_client(tmp_path)
    resp = client.post(
        '/create',
        data={
            'model': 'DMG MORI CTX alpha 500',
            'machine_type': 'Токарный',
            'cnc_system': 'Sinumerik 840D',
            'machine_manufacturer': 'DMG MORI',
            'inventory_number': 'INV-001',
            'machine_description': 'Токарный станок с приводным инструментом',
        },
        follow_redirects=True,
    )
    assert resp.status_code == 200
    body = resp.get_data(as_text=True)
    assert 'DMG MORI CTX alpha 500' in body
    assert 'INV-001' in body


def test_search_by_model(tmp_path):
    client = make_client(tmp_path)
    client.post(
        '/create',
        data={
            'model': 'Haas VF-2',
            'machine_type': 'Фрезерный',
            'cnc_system': 'Haas NGC',
            'machine_manufacturer': 'Haas',
            'inventory_number': 'INV-010',
            'machine_description': '',
        },
    )
    client.post(
        '/create',
        data={
            'model': 'Mazak Quick Turn 250',
            'machine_type': 'Токарный',
            'cnc_system': 'Mazatrol SmoothG',
            'machine_manufacturer': 'Mazak',
            'inventory_number': 'INV-011',
            'machine_description': '',
        },
    )

    resp = client.get('/?q=VF-2')
    body = resp.get_data(as_text=True)
    assert resp.status_code == 200
    assert 'Haas VF-2' in body
    assert 'Mazak Quick Turn 250' not in body


def test_edit_and_delete(tmp_path):
    client = make_client(tmp_path)
    client.post(
        '/create',
        data={
            'model': 'Old Model',
            'machine_type': 'Фрезерный',
            'cnc_system': 'Fanuc 0i-MF',
            'machine_manufacturer': 'Fanuc',
            'inventory_number': 'INV-777',
            'machine_description': 'Черновая запись',
        },
    )

    resp_edit = client.post(
        '/1/edit',
        data={
            'model': 'Updated Model',
            'machine_type': 'Фрезерный',
            'cnc_system': 'Fanuc 0i-MF Plus',
            'machine_manufacturer': 'Fanuc',
            'inventory_number': 'INV-777',
            'machine_description': 'Обновлённая запись',
        },
        follow_redirects=True,
    )
    assert resp_edit.status_code == 200
    assert 'Updated Model' in resp_edit.get_data(as_text=True)

    resp_del = client.post('/1/delete', follow_redirects=True)
    assert resp_del.status_code == 200
    assert 'Updated Model' not in resp_del.get_data(as_text=True)