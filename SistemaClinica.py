from Paciente import Paciente
#clase para administar 
class SistemaClinica:
    def __init__(self):
        self.lista_pacientes = []
    
    #agrega paciente
    def agregar_paciente(self, paciente):
        self.lista_pacientes.append(paciente)

    def generar_reporte_costos(self):
        print("=== REPORTE DE FACTURACIÓN CLÍNICA ===")
        total_facturacion = 0
        total_tasa = 0
        
        #recorre la lista de pacientes
        for paciente in self.lista_pacientes:
            print(paciente.mostrar_informacion())
            costo_tratamiento = paciente.calcular_costo_tratamiento()
            costo_final = paciente.calcular_costo_final()
            total_facturacion += costo_final
            total_tasa += costo_tratamiento * Paciente.TASA_ADM_CLINICA

        #imprime totales 
        print(f"TOTAL FACTURACIÓN CLINICA: ${int(total_facturacion):,}".replace(",", "."))
        print(f"TOTAL INGRESOS por Tasa Administrativa (5%): ${int(total_tasa):,}".replace(",", "."))