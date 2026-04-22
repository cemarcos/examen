from flask import Flask, render_template, request, redirect, url_for
import models

app = Flask(__name__)

models.init_db()

# 📅 Mostrar agenda
@app.route('/')
def index():
    conn = models.get_db()
    citas = conn.execute('SELECT * FROM pacientes').fetchall()
    conn.close()
    return render_template('index.html', citas=citas)

# ➕ Agendar cita
@app.route('/nuevo', methods=['GET', 'POST'])
def nuevo():
    if request.method == 'POST':
        mascota = request.form['mascota']
        propietario = request.form['propietario']
        especie = request.form['especie']
        fecha = request.form['fecha']

        conn = models.get_db()
        conn.execute(
            'INSERT INTO pacientes (mascota, propietario, especie, fecha) VALUES (?, ?, ?, ?)',
            (mascota, propietario, especie, fecha)
        )
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    return render_template('nuevo.html')

# ✏️ Editar cita
@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    conn = models.get_db()

    if request.method == 'POST':
        mascota = request.form['mascota']
        propietario = request.form['propietario']
        especie = request.form['especie']
        fecha = request.form['fecha']

        conn.execute(
            'UPDATE pacientes SET mascota=?, propietario=?, especie=?, fecha=? WHERE id=?',
            (mascota, propietario, especie, fecha, id)
        )
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    cita = conn.execute('SELECT * FROM pacientes WHERE id=?', (id,)).fetchone()
    conn.close()
    return render_template('editar.html', cita=cita)

# ❌ Cancelar cita
@app.route('/eliminar/<int:id>')
def eliminar(id):
    conn = models.get_db()
    conn.execute('DELETE FROM pacientes WHERE id=?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)