import sqlite3

DEFAULT_DB = 'machines.db'


def get_connection(db_path=DEFAULT_DB):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path=DEFAULT_DB):
    with get_connection(db_path) as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS machines (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                model TEXT NOT NULL,
                machine_type TEXT NOT NULL,
                cnc_system TEXT NOT NULL,
                machine_manufacturer TEXT NOT NULL,
                machine_description TEXT,
                inventory_number TEXT NOT NULL
            )
        ''')


def get_machines(search='', db_path=DEFAULT_DB):
    with get_connection(db_path) as conn:
        if search:
            return conn.execute(
                'SELECT * FROM machines WHERE model LIKE ? ORDER BY id DESC',
                (f'%{search}%',)
            ).fetchall()
        return conn.execute('SELECT * FROM machines ORDER BY id DESC').fetchall()


def get_machine(machine_id, db_path=DEFAULT_DB):
    with get_connection(db_path) as conn:
        return conn.execute(
            'SELECT * FROM machines WHERE id = ?',
            (machine_id,)
        ).fetchone()


def create_machine(
    model,
    machine_type,
    cnc_system,
    machine_manufacturer,
    machine_description,
    inventory_number,
    db_path=DEFAULT_DB,
):
    with get_connection(db_path) as conn:
        cursor = conn.execute(
            '''
            INSERT INTO machines (
                model,
                machine_type,
                cnc_system,
                machine_manufacturer,
                machine_description,
                inventory_number
            )
            VALUES (?, ?, ?, ?, ?, ?)
            ''',
            (
                model,
                machine_type,
                cnc_system,
                machine_manufacturer,
                machine_description,
                inventory_number,
            ),
        )
        return cursor.lastrowid


def update_machine(
    machine_id,
    model,
    machine_type,
    cnc_system,
    machine_manufacturer,
    machine_description,
    inventory_number,
    db_path=DEFAULT_DB,
):
    with get_connection(db_path) as conn:
        cursor = conn.execute(
            '''
            UPDATE machines
            SET model = ?,
                machine_type = ?,
                cnc_system = ?,
                machine_manufacturer = ?,
                machine_description = ?,
                inventory_number = ?
            WHERE id = ?
            ''',
            (
                model,
                machine_type,
                cnc_system,
                machine_manufacturer,
                machine_description,
                inventory_number,
                machine_id,
            ),
        )
        return cursor.rowcount > 0


def delete_machine(machine_id, db_path=DEFAULT_DB):
    with get_connection(db_path) as conn:
        cursor = conn.execute('DELETE FROM machines WHERE id = ?', (machine_id,))
        return cursor.rowcount > 0