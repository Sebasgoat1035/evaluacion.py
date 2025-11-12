from PacienteGeneral import PacienteGeneral
from PacienteUrgencias import PacienteUrgencias
from PacienteUCI import PacienteUCI
from SistemaClinica import SistemaClinica

def main():
    sistema = SistemaClinica() #una lista vacia de pacientes
    
    #pa que se repita hasta quiera salir
    while True:
        print("\n MENÚ CLÍNICA ")
        print("1. Agregar paciente")
        print("2. Salir")

        opcion = input("Seleccione una opción: ") #toma la opcion del usuario

        if opcion == "1":
            #ingresa datos del paciente
            print("\nAgregar paciente")
            nombre = input("Nombre: ")
            identificacion = input("Identificación: ")
            costo_base = float(input("Costo base del servicio: "))
            tipo = input("Tipo (general / urgencias / uci): ").lower()

            if tipo == "general":
                tipo_consulta = input("Tipo de consulta: ")
                descuento_eps = float(input("Descuento EPS (ej. 0.10 para 10%): "))
                #crea instancia de PacienteGeneral 
                paciente = PacienteGeneral(nombre, identificacion, costo_base, tipo_consulta, descuento_eps)

            elif tipo == "urgencias":
                #para urgencias pide nivel de prioridad
                prioridad = int(input("Nivel de prioridad (1-5): "))
                paciente = PacienteUrgencias(nombre, identificacion, costo_base, prioridad)

            elif tipo == "uci":
                #para uci pide dias y si requiere soporte vital
                dias = int(input("Días de hospitalización: "))
                soporte = input("¿Requiere soporte vital? (s/n): ").lower() == "s"
                paciente = PacienteUCI(nombre, identificacion, costo_base, dias, soporte)

            else:
                #si el tipo no es valido y vuelve al menu
                print("Tipo de paciente no válido.")
                continue
            #agrega el paciente creado al sistema
            sistema.agregar_paciente(paciente)
            print("paciente agregado correctamente.\n")
            #genera el reporte de costos
            sistema.generar_reporte_costos()

        elif opcion == "2":
            print("saliendo del sistema.")
            break

        else:
            print("opción no valida, intente de nuevo.")
#punto de entrada del script, ejecuta main() 
if __name__ == "__main__":
    main()
