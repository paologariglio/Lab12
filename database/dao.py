from database.DB_connect import DBConnect
from model.rotta import Rotta


class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    # TODO
    @staticmethod
    def get_rotte(year):
        conn = DBConnect.get_connection()
        if conn is None:
            print("Connessione al database non riuscita")
            return []

        cursor = conn.cursor(dictionary=True)
        result = []
        try:
            query = """SELECT id, id_magazzino1, id_magazzino2, distanza, tipo_strada, anno 
                        FROM rotta 
                        WHERE anno<=%s"""
            cursor.execute(query,(year,))
            for row in cursor:
                rotta = Rotta(**row)
                result.append(rotta)

        finally:
            cursor.close()
            conn.close()

        return result

