from Paciente import Paciente
#clase hija
class PacienteUCI(Paciente):
    COSTO_DIA_UCI = 800000
    #constructor
    def __init__(self, nombre, identificacion, costo_base_servicio, dias_hospitalizacion, soporte_vital):
        #llama al construtor de la classe padre
        super().__init__(nombre, identificacion, costo_base_servicio, dias_hospitalizacion)
        self.__soporte_vital = soporte_vital

    def calcular_costo_tratamiento(self):
        return self.get_costo_base_servicio() + (self._dias_hospitalizacion * PacienteUCI.COSTO_DIA_UCI)

    def mostrar_informacion(self):
        soporte = "con Soporte" if self.__soporte_vital else "sin Soporte"
        return f"3. Paciente: {self.get_nombre()} (UCI - {self._dias_hospitalizacion} dias, {soporte}) -> Costo Final: ${int(self.calcular_costo_final()):,}"