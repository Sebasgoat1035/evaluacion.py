from Paciente import Paciente
#clase hija de paciente
class PacienteGeneral(Paciente):
    #constructor
    def __init__(self, nombre, identificacion, costo_base_servicio, tipo_consulta, descuento_eps):
        super().__init__(nombre, identificacion, costo_base_servicio)
        self.__tipo_consulta = tipo_consulta
        self.__descuento_eps = descuento_eps
    
    #calcualar costo tratamiento
    def calcular_costo_tratamiento(self):
        return self.get_costo_base_servicio() * (1 - self.__descuento_eps)

    def mostrar_informacion(self):
        return f"1. paciente: {self.get_nombre()} (General - {self.__tipo_consulta}) -> Costo Final: ${int(self.calcular_costo_final()):,}"