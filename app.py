import os
from flask import Flask, flash, redirect, render_template, request, url_for

import db


def create_app(db_path=None):
    app = Flask(__name__)
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key')
    app.config['DB_PATH'] = db_path or os.environ.get('DB_PATH', db.DEFAULT_DB)

    db.init_db(app.config['DB_PATH'])

    def get_db_path():
        return app.config['DB_PATH']

    @app.route('/')
    def index():
        search = request.args.get('q', '').strip()
        machines = db.get_machines(search=search, db_path=get_db_path())
        return render_template('index.html', machines=machines, search=search)

    @app.route('/create', methods=['GET', 'POST'])
    def create():
        if request.method == 'POST':
            data = {
                'model': request.form.get('model', '').strip(),
                'machine_type': request.form.get('machine_type', '').strip(),
                'cnc_system': request.form.get('cnc_system', '').strip(),
                'machine_manufacturer': request.form.get('machine_manufacturer', '').strip(),
                'inventory_number': request.form.get('inventory_number', '').strip(),
                'machine_description': request.form.get('machine_description', '').strip(),
            }

            required = ['model', 'machine_type', 'cnc_system', 'machine_manufacturer', 'inventory_number']
            if any(not data[field] for field in required):
                flash('Заполните все обязательные поля.')
                return render_template('create.html', form=data), 400

            db.create_machine(
                model=data['model'],
                machine_type=data['machine_type'],
                cnc_system=data['cnc_system'],
                machine_manufacturer=data['machine_manufacturer'],
                machine_description=data['machine_description'],
                inventory_number=data['inventory_number'],
                db_path=get_db_path(),
            )
            flash('Станок добавлен.')
            return redirect(url_for('index'))

        return render_template('create.html', form={})

    @app.route('/<int:machine_id>/edit', methods=['GET', 'POST'])
    def edit(machine_id):
        machine = db.get_machine(machine_id, db_path=get_db_path())
        if machine is None:
            return 'Станок не найден', 404

        if request.method == 'POST':
            model = request.form.get('model', '').strip()
            machine_type = request.form.get('machine_type', '').strip()
            cnc_system = request.form.get('cnc_system', '').strip()
            machine_manufacturer = request.form.get('machine_manufacturer', '').strip()
            inventory_number = request.form.get('inventory_number', '').strip()
            machine_description = request.form.get('machine_description', '').strip()

            if not all([model, machine_type, cnc_system, machine_manufacturer, inventory_number]):
                flash('Заполните все обязательные поля.')
                return render_template('edit.html', machine=machine), 400

            db.update_machine(
                machine_id=machine_id,
                model=model,
                machine_type=machine_type,
                cnc_system=cnc_system,
                machine_manufacturer=machine_manufacturer,
                machine_description=machine_description,
                inventory_number=inventory_number,
                db_path=get_db_path(),
            )
            flash('Данные станка обновлены.')
            return redirect(url_for('index'))

        return render_template('edit.html', machine=machine)

    @app.route('/<int:machine_id>/delete', methods=['POST'])
    def delete(machine_id):
        deleted = db.delete_machine(machine_id, db_path=get_db_path())
        if not deleted:
            return 'Станок не найден', 404
        flash('Станок удалён.')
        return redirect(url_for('index'))

    return app


app = create_app()

if __name__ == '__main__':
    app.run(debug=True)