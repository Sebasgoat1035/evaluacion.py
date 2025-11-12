from Paciente import Paciente
#clase hija de paciente
class PacienteUrgencias(Paciente):
    RECARGO_URGENCIAS = 50000
    #constructor
    def __init__(self, nombre, identificacion, costo_base_servicio, prioridad):
        super().__init__(nombre, identificacion, costo_base_servicio)
        self.__prioridad = prioridad

    def calcular_costo_tratamiento(self):
        return self.get_costo_base_servicio() + PacienteUrgencias.RECARGO_URGENCIAS

    def mostrar_informacion(self):
        return f"2. Paciente: {self.get_nombre()} (Urgencias - Prioridad {self.__prioridad}) -> Costo Final: ${int(self.calcular_costo_final()):,}"
