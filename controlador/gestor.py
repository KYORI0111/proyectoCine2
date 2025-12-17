# controlador/gestor.py

class EmpleadoControlador:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

    def iniciar_venta(self):
        # 1. Obtener y mostrar película
        peli = self.modelo.obtener_datos_pelicula()
        self.vista.mostrar_mensaje(f"Película: {peli.titulo} ({peli.genero})")
        
        # 2. Elegir Horario
        horas = self.modelo.listar_horarios()
        self.vista.mostrar_mensaje(f"Horarios disponibles: {horas}")
        hora_sel = self.vista.solicitar_dato("Seleccione la hora")

        # 3. Elegir Asiento
        libres = self.modelo.listar_asientos_libres()
        self.vista.mostrar_mensaje(f"Asientos disponibles: {libres}")
        asiento_sel = self.vista.solicitar_dato("Seleccione su asiento")

        # 4. Finalizar
        self.vista.mostrar_mensaje("Procesando pago...")
        if self.modelo.registrar_pago_y_boleto(peli.titulo, hora_sel, asiento_sel):
            self.vista.imprimir_ticket(peli, hora_sel, asiento_sel)