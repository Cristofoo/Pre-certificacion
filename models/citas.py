
from config.mysqlconnection import connectToMySQL
from datetime import date

class Cita:
	@staticmethod
	def get_by_usuario(usuario_id):
		query = "SELECT * FROM citas WHERE usuario_id = %s ORDER BY fecha ASC;"
		return connectToMySQL('citas_db').query_db(query, (usuario_id,))

	@staticmethod
	def get_proximas(usuario_id):
		query = "SELECT * FROM citas WHERE usuario_id = %s AND fecha >= %s ORDER BY fecha ASC;"
		return connectToMySQL('citas_db').query_db(query, (usuario_id, str(date.today())))

	@staticmethod
	def get_anteriores(usuario_id):
		query = "SELECT * FROM citas WHERE usuario_id = %s AND fecha < %s ORDER BY fecha DESC;"
		return connectToMySQL('citas_db').query_db(query, (usuario_id, str(date.today())))

	@staticmethod
	def create(tipo, fecha, usuario_id):
		query = "INSERT INTO citas (tipo, fecha, usuario_id) VALUES (%s, %s, %s);"
		return connectToMySQL('citas_db').query_db(query, (tipo, fecha, usuario_id))

	@staticmethod
	def get_by_id(cita_id):
		query = "SELECT * FROM citas WHERE id = %s;"
		result = connectToMySQL('citas_db').query_db(query, (cita_id,))
		return result[0] if result else None

	@staticmethod
	def update(cita_id, tipo, fecha):
		query = "UPDATE citas SET tipo = %s, fecha = %s WHERE id = %s;"
		return connectToMySQL('citas_db').query_db(query, (tipo, fecha, cita_id))

	@staticmethod
	def delete(cita_id):
		query = "DELETE FROM citas WHERE id = %s;"
		return connectToMySQL('citas_db').query_db(query, (cita_id,))
