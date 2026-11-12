class ConductorDespachoModel:
    def __init__(self, Id, RUNConductor, Nombre):
        self.id = Id
        self.run_conductor = RUNConductor
        self.nombre = Nombre

    def to_dict(self):
        return {
            "Id": self.id,
            "RUNConductor": self.run_conductor,
            "Nombre": self.nombre
        }
    

#    def get_conductor_despacho(self, conductor_id):
#        query = "SELECT * FROM conductor_despacho WHERE conductor_id = %s"
#        result = self.db.execute(query, (conductor_id,))
#        return result.fetchall()
#
#    def add_conductor_despacho(self, conductor_id, despacho_id):
#        query = "INSERT INTO conductor_despacho (conductor_id, despacho_id) VALUES (%s, %s)"
#        self.db.execute(query, (conductor_id, despacho_id))
#        self.db.commit()
#
#    def update_conductor_despacho(self, conductor_id, despacho_id):
#        query = "UPDATE conductor_despacho SET despacho_id = %s WHERE conductor_id = %s"
#        self.db.execute(query, (despacho_id, conductor_id))
#        self.db.commit()
#
#    def delete_conductor_despacho(self, conductor_id):
#        query = "DELETE FROM conductor_despacho WHERE conductor_id = %s"
#        self.db.execute(query, (conductor_id,))
#        self.db.commit()

