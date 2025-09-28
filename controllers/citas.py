from flask import render_template, session, redirect, flash
from models.citas import Cita


def mostrar_citas():
	if 'user_id' not in session:
		return redirect('/')
	proximas = Cita.get_proximas(session['user_id'])
	anteriores = Cita.get_anteriores(session['user_id'])
	return render_template('dashboard.html', proximas=proximas, anteriores=anteriores, nombre=session.get('nombre'))

def editar_cita_form(cita_id):
	if 'user_id' not in session:
		return redirect('/')
	cita = Cita.get_by_id(cita_id)
	from datetime import date
	if not cita or cita['usuario_id'] != session['user_id']:
		flash('No tienes permiso para editar esta cita.', 'error')
		return redirect('/dashboard')
	if cita['estado'] != 'Pendiente' or cita['fecha'] < str(date.today()):
		flash('Solo puedes editar citas pendientes y futuras.', 'error')
		return redirect('/dashboard')
	return render_template('editar_cita.html', cita=cita)

def editar_cita(cita_id):
	if 'user_id' not in session:
		return redirect('/')
	cita = Cita.get_by_id(cita_id)
	from datetime import date
	if not cita or cita['usuario_id'] != session['user_id']:
		flash('No tienes permiso para editar esta cita.', 'error')
		return redirect('/dashboard')
	if cita['estado'] != 'Pendiente' or cita['fecha'] < str(date.today()):
		flash('Solo puedes editar citas pendientes y futuras.', 'error')
		return redirect('/dashboard')
	tipo = request.form['tipo']
	fecha = request.form['fecha']
	errors = []
	if not tipo or not fecha:
		errors.append('Todos los campos son obligatorios.')
	if fecha < str(date.today()):
		errors.append('No puedes agendar una cita en una fecha pasada.')
	if errors:
		for error in errors:
			flash(error, 'error')
		return redirect(f'/citas/editar/{cita_id}')
	Cita.update(cita_id, tipo, fecha)
	flash('Cita actualizada exitosamente.', 'success')
	return redirect('/dashboard')

def eliminar_cita(cita_id):
	if 'user_id' not in session:
		return redirect('/')
	cita = Cita.get_by_id(cita_id)
	from datetime import date
	if not cita or cita['usuario_id'] != session['user_id']:
		flash('No tienes permiso para eliminar esta cita.', 'error')
		return redirect('/dashboard')
	if cita['estado'] != 'Pendiente' or cita['fecha'] < str(date.today()):
		flash('Solo puedes eliminar citas pendientes y futuras.', 'error')
		return redirect('/dashboard')
	Cita.delete(cita_id)
	flash('Cita eliminada exitosamente.', 'success')
	return redirect('/dashboard')
