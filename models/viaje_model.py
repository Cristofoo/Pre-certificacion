from config.mysqlconnection import connectToMySQL
from datetime import date

class Viaje:
    @staticmethod
    def create(destino, descripcion, fecha_inicio, fecha_fin, usuario_id):
        query = "INSERT INTO viajes (destino, descripcion, fecha_inicio, fecha_fin, usuario_id) VALUES (%s, %s, %s, %s, %s);"
        return connectToMySQL('citas_db').query_db(query, (destino, descripcion, fecha_inicio, fecha_fin, usuario_id))

    @staticmethod
    def get_by_id(viaje_id):
        query = "SELECT * FROM viajes WHERE id = %s;"
        result = connectToMySQL('citas_db').query_db(query, (viaje_id,))
        return result[0] if result else None

    @staticmethod
    def get_all():
        query = "SELECT * FROM viajes ORDER BY fecha_inicio ASC;"
        return connectToMySQL('citas_db').query_db(query)

    @staticmethod
    def get_by_usuario(usuario_id):
        query = "SELECT * FROM viajes WHERE usuario_id = %s ORDER BY fecha_inicio ASC;"
        return connectToMySQL('citas_db').query_db(query, (usuario_id,))

    @staticmethod
    def delete(viaje_id):
        query = "DELETE FROM viajes WHERE id = %s;"
        return connectToMySQL('citas_db').query_db(query, (viaje_id,))

class UsuarioViaje:
    @staticmethod
    def join(usuario_id, viaje_id):
        query = "INSERT INTO usuarios_viajes (usuario_id, viaje_id) VALUES (%s, %s);"
        return connectToMySQL('citas_db').query_db(query, (usuario_id, viaje_id))

    @staticmethod
    def cancel(usuario_id, viaje_id):
        query = "DELETE FROM usuarios_viajes WHERE usuario_id = %s AND viaje_id = %s;"
        return connectToMySQL('citas_db').query_db(query, (usuario_id, viaje_id))

    @staticmethod
    def get_joined_trips(usuario_id):
        query = "SELECT v.* FROM viajes v JOIN usuarios_viajes uv ON v.id = uv.viaje_id WHERE uv.usuario_id = %s;"
        return connectToMySQL('citas_db').query_db(query, (usuario_id,))

    @staticmethod
    def get_users_for_trip(viaje_id):
        query = "SELECT u.* FROM usuarios u JOIN usuarios_viajes uv ON u.id = uv.usuario_id WHERE uv.viaje_id = %s;"
        return connectToMySQL('citas_db').query_db(query, (viaje_id,))
