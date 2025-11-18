class Hospital:
    def __init__(self, nombre, direccion):
        self.nombre = nombre
        self.direccion = direccion
        self.listaDoctores = []

    def agregarDoctor(self, doctor):
        self.listaDoctores.append(doctor)

    def obtenerDoctores(self):
        return self.listaDoctores

    def buscarDoctorPorDni(self, dni):
        for doctor in self.listaDoctores:
            if doctor.dni == dni:
                return doctor
        return None