from abc import ABC, abstractmethod
#clase abstracta paciente
class Paciente(ABC):
    TASA_ADM_CLINICA = 0.05  #5% tasa administrativa
    #constructor
    def __init__(self, nombre, identificacion, costo_base_servicio, dias_hospitalizacion=0):
        self.__nombre = nombre
        self.__identificacion = identificacion
        self.__costo_base_servicio = costo_base_servicio
        self._dias_hospitalizacion = dias_hospitalizacion
    #getter para acceder a los atributos privados
    def get_nombre(self):
        return self.__nombre

    def get_identificacion(self):
        return self.__identificacion

    def get_costo_base_servicio(self):
        return self.__costo_base_servicio
    
    #setter para modificar el costo
    def set_costo_base_servicio(self, valor):
        self.__costo_base_servicio = valor

    @abstractmethod
    def calcular_costo_tratamiento(self):
        pass

    def calcular_costo_final(self):
        costo_tratamiento = self.calcular_costo_tratamiento()
        return costo_tratamiento * (1 + Paciente.TASA_ADM_CLINICA)

    def mostrar_informacion(self):
        return f"Paciente: {self.__nombre} -> Costo Final: ${int(self.calcular_costo_final()):,}"
