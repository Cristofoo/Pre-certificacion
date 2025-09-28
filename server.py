

from flask import Flask, render_template, request, redirect, session, flash, url_for
from config.mysqlconnection import connectToMySQL
from models.usuario_model import Usuario
import re
from controllers.viajes import dashboard, agregar_viaje, ver_viaje, unirse_viaje, cancelar_viaje, eliminar_viaje

app = Flask(__name__)
app.secret_key = 'supersecretkey'

# Ruta para mostrar formulario de edición de cita
@app.route('/citas/editar/<int:cita_id>')
def editar_cita_form_route(cita_id):
	return editar_cita_form(cita_id)

# Ruta para procesar edición de cita
@app.route('/citas/editar/<int:cita_id>', methods=['POST'])
def editar_cita_route(cita_id):
	return editar_cita(cita_id)

# Ruta para eliminar cita
@app.route('/citas/eliminar/<int:cita_id>')
def eliminar_cita_route(cita_id):
	return eliminar_cita(cita_id)

# Ruta de inicio
@app.route('/')
def index():
	return render_template('login.html')

# Ruta de registro
@app.route('/register', methods=['POST'])
def register():
	nombre = request.form['nombre']
	email = request.form['email']
	password = request.form['password']
	confirm_pw = request.form['confirm_pw']
	errors = []
	if not nombre or not email or not password or not confirm_pw:
		errors.append('Todos los campos son obligatorios.')
	if password != confirm_pw:
		errors.append('Las contraseñas no coinciden.')
	if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
		errors.append('Email inválido.')
	if len(password) < 6:
		errors.append('La contraseña debe tener al menos 6 caracteres.')
	if Usuario.get_by_email(email):
		errors.append('El email ya está registrado.')
	if errors:
		for error in errors:
			flash(error, 'error')
		return redirect('/')
	Usuario.create(nombre, email, password)
	flash('Registro exitoso. Inicia sesión.', 'success')
	return redirect('/')

# Ruta de login
@app.route('/login', methods=['POST'])
def login():
	email = request.form['email']
	password = request.form['password']
	user = Usuario.get_by_email(email)
	if not user or not Usuario.check_password(user, password):
		flash('Credenciales incorrectas.', 'error')
		return redirect('/')
	session['user_id'] = user['id']
	session['nombre'] = user['nombre']
	return redirect('/dashboard')


# Dashboard de viajes
@app.route('/dashboard')
def dashboard_route():
	return dashboard()

# Agregar viaje
@app.route('/viajes/nuevo', methods=['GET', 'POST'])
def agregar_viaje_route():
	return agregar_viaje()

# Ver detalles de viaje
@app.route('/viajes/<int:viaje_id>')
def ver_viaje_route(viaje_id):
	return ver_viaje(viaje_id)

# Unirse a viaje
@app.route('/viajes/unirse/<int:viaje_id>')
def unirse_viaje_route(viaje_id):
	return unirse_viaje(viaje_id)

# Cancelar unión a viaje
@app.route('/viajes/cancelar/<int:viaje_id>')
def cancelar_viaje_route(viaje_id):
	return cancelar_viaje(viaje_id)

# Eliminar viaje
@app.route('/viajes/eliminar/<int:viaje_id>')
def eliminar_viaje_route(viaje_id):
	return eliminar_viaje(viaje_id)

# Ruta para mostrar formulario de nueva cita
@app.route('/citas/nueva')
def nueva_cita():
	if 'user_id' not in session:
		return redirect('/')
	return render_template('agregar_cita.html')

# Ruta para procesar nueva cita
@app.route('/citas/nueva', methods=['POST'])
def crear_cita():
	if 'user_id' not in session:
		return redirect('/')
	tipo = request.form['tipo']
	fecha = request.form['fecha']
	errors = []
	if not tipo or not fecha:
		errors.append('Todos los campos son obligatorios.')
	from datetime import date
	if fecha < str(date.today()):
		errors.append('No puedes agendar una cita en una fecha pasada.')
	if errors:
		for error in errors:
			flash(error, 'error')
		return redirect('/citas/nueva')
	from models.citas import Cita
	Cita.create(tipo, fecha, session['user_id'])
	flash('Cita agregada exitosamente.', 'success')
	return redirect('/dashboard')

# Ruta de logout
@app.route('/logout')
def logout():
	session.clear()
	return redirect('/')

if __name__ == '__main__':
	app.run(debug=True)

# Ruta de dashboard para mostrar citas
@app.route('/dashboard')
def dashboard():
	return mostrar_citas()

# Ruta de inicio
@app.route('/')
def index():
	return render_template('login.html')

# Ruta de registro
@app.route('/register', methods=['POST'])
def register():
	nombre = request.form['nombre']
	email = request.form['email']
	password = request.form['password']
	confirm_pw = request.form['confirm_pw']
	errors = []
	if not nombre or not email or not password or not confirm_pw:
		errors.append('Todos los campos son obligatorios.')
	if password != confirm_pw:
		errors.append('Las contraseñas no coinciden.')
	if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
		errors.append('Email inválido.')
	if len(password) < 6:
		errors.append('La contraseña debe tener al menos 6 caracteres.')
	if Usuario.get_by_email(email):
		errors.append('El email ya está registrado.')
	if errors:
		for error in errors:
			flash(error, 'error')
		return redirect('/')
	Usuario.create(nombre, email, password)
	flash('Registro exitoso. Inicia sesión.', 'success')
	return redirect('/')

# Ruta de login
@app.route('/login', methods=['POST'])
def login():
	email = request.form['email']
	password = request.form['password']
	user = Usuario.get_by_email(email)
	if not user or not Usuario.check_password(user, password):
		flash('Credenciales incorrectas.', 'error')
		return redirect('/')
	session['user_id'] = user['id']
	session['nombre'] = user['nombre']
	return redirect('/dashboard')

# Ruta de logout
@app.route('/logout')
def logout():
	session.clear()
	return redirect('/')

if __name__ == '__main__':
	app.run(debug=True)
