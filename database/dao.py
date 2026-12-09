from database.DB_connect import DBConnect
from model.stazione import Stazione

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def get_all_stazioni():
        cnx = DBConnect.get_connection()

        if cnx is None:
            return None

        result = []
        cursor = cnx.cursor(dictionary=True)
        query = "SELECT * FROM stazione"

        try:
            cursor.execute(query)
            for row in cursor:
                result.append(Stazione(**row))

        except Exception as e:
            result = None

        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_tratte_per_anno(year):
        cnx = DBConnect.get_connection()
        if cnx is None:
            return None

        result = []
        cursor = cnx.cursor(dictionary=True)
        query = "SELECT id_stazione1, id_stazione2 FROM tratta WHERE anno <= %s"  #stazioni scelte per anno

        try:
            cursor.execute(query, (year,))
            for row in cursor:
                result.append((row["id_stazione1"], row["id_stazione2"]))

        except Exception as e:
            result = None

        finally:
            cursor.close()
            cnx.close()

        return result