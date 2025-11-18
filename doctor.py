class Doctor:
    def __init__(self, dni, nombre, especialidad, telefono):
        self.dni = dni
        self.nombre = nombre
        self.especialidad = especialidad
        self.telefono = telefono

    def obtenerInformacion(self):
        return {
            'dni': self.dni,
            'nombre': self.nombre,
            'especialidad': self.especialidad,
            'telefono': self.telefono
        }