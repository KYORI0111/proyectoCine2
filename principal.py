# principal.py
from modelo.sistema import SistemaBoletos
from vista.interfaz import PantallaCine
from controlador.gestor import EmpleadoControlador

if __name__ == "__main__":
    # Instanciamos los componentes
    modelo = SistemaBoletos()
    vista = PantallaCine()
    
    # Creamos el controlador y arrancamos
    controlador = EmpleadoControlador(modelo, vista)
    controlador.iniciar_venta()