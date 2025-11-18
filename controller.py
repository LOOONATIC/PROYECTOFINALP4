from hospital import Hospital
from doctor import Doctor


class Controller:
    def __init__(self):
        self.hospital = None

    def crearHospital(self, nombre, direccion):
        self.hospital = Hospital(nombre, direccion)
        return self.hospital

    def agregarDoctor(self, dni, nombre, especialidad, telefono):
        if self.hospital:
            nuevoDoctor = Doctor(dni, nombre, especialidad, telefono)
            self.hospital.agregarDoctor(nuevoDoctor)
            return True
        return False

    def searchByDni(self, dni):
        if self.hospital:
            doctor = self.hospital.buscarDoctorPorDni(dni)
            if doctor:
                return {
                    'doctor': doctor.obtenerInformacion(),
                    'hospital': {
                        'nombre': self.hospital.nombre,
                        'direccion': self.hospital.direccion
                    }
                }
        return None

    def obtenerTodosDoctores(self):
        if self.hospital:
            return self.hospital.obtenerDoctores()
        return []