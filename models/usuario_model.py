from config.mysqlconnection import connectToMySQL
import hashlib

class Usuario:
	@staticmethod
	def create(nombre, email, password):
		hashed_pw = hashlib.sha256(password.encode()).hexdigest()
		query = "INSERT INTO usuarios (nombre, email, password) VALUES (%s, %s, %s);"
		return connectToMySQL('citas_db').query_db(query, (nombre, email, hashed_pw))

	@staticmethod
	def get_by_email(email):
		query = "SELECT * FROM usuarios WHERE email = %s;"
		result = connectToMySQL('citas_db').query_db(query, (email,))
		return result[0] if result else None

	@staticmethod
	def check_password(user, password):
		hashed_pw = hashlib.sha256(password.encode()).hexdigest()
		return user['password'] == hashed_pw
