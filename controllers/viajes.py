from flask import render_template, session, redirect, flash, request
from models.viaje_model import Viaje, UsuarioViaje
from models.usuario_model import Usuario
from datetime import date

def dashboard():
    if 'user_id' not in session:
        return redirect('/')
    creados = Viaje.get_by_usuario(session['user_id'])
    unidos = UsuarioViaje.get_joined_trips(session['user_id'])
    otros = [v for v in Viaje.get_all() if v['usuario_id'] != session['user_id'] and v['id'] not in [u['id'] for u in unidos]]
    return render_template('dashboard.html', creados=creados, unidos=unidos, otros=otros, nombre=session.get('nombre'))

def agregar_viaje():
    if 'user_id' not in session:
        return redirect('/')
    if request.method == 'GET':
        return render_template('agregar_viaje.html')
    destino = request.form['destino']
    descripcion = request.form['descripcion']
    fecha_inicio = request.form['fecha_inicio']
    fecha_fin = request.form['fecha_fin']
    errors = []
    if not destino or not fecha_inicio or not fecha_fin:
        errors.append('Todos los campos son obligatorios.')
    if fecha_inicio < str(date.today()) or fecha_fin < fecha_inicio:
        errors.append('Las fechas deben ser válidas y futuras.')
    if errors:
        for error in errors:
            flash(error, 'error')
        return render_template('agregar_viaje.html')
    Viaje.create(destino, descripcion, fecha_inicio, fecha_fin, session['user_id'])
    flash('Viaje creado exitosamente.', 'success')
    return redirect('/dashboard')

def ver_viaje(viaje_id):
    if 'user_id' not in session:
        return redirect('/')
    viaje = Viaje.get_by_id(viaje_id)
    usuarios = UsuarioViaje.get_users_for_trip(viaje_id)
    return render_template('detalle_viaje.html', viaje=viaje, usuarios=[u for u in usuarios if u['id'] != viaje['usuario_id']])

def unirse_viaje(viaje_id):
    if 'user_id' not in session:
        return redirect('/')
    UsuarioViaje.join(session['user_id'], viaje_id)
    flash('Te has unido al viaje.', 'success')
    return redirect('/dashboard')

def cancelar_viaje(viaje_id):
    if 'user_id' not in session:
        return redirect('/')
    UsuarioViaje.cancel(session['user_id'], viaje_id)
    flash('Has cancelado tu participación en el viaje.', 'success')
    return redirect('/dashboard')

def eliminar_viaje(viaje_id):
    if 'user_id' not in session:
        return redirect('/')
    viaje = Viaje.get_by_id(viaje_id)
    if viaje and viaje['usuario_id'] == session['user_id']:
        Viaje.delete(viaje_id)
        flash('Viaje eliminado.', 'success')
    else:
        flash('No tienes permiso para eliminar este viaje.', 'error')
    return redirect('/dashboard')
