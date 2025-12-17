# modelo/sistema.py

class Pelicula:
    def __init__(self, titulo, genero, clasificacion):
        self.titulo = titulo
        self.genero = genero
        self.clasificacion = clasificacion

class Asiento:
    def __init__(self, codigo):
        self.codigo = codigo
        self.ocupado = False

class SistemaBoletos:
    def __init__(self):
        # Datos iniciales (Objetos)
        self.pelicula_actual = Pelicula("Avengers", "Acción", "PG-13")
        self.horarios_disponibles = ["14:00", "17:00", "21:00"]
        self.asientos = [Asiento("A1"), Asiento("A2"), Asiento("B1"), Asiento("B2")]

    def obtener_datos_pelicula(self):
        return self.pelicula_actual

    def listar_horarios(self):
        return self.horarios_disponibles

    def listar_asientos_libres(self):
        return [a.codigo for a in self.asientos if not a.ocupado]

    def registrar_pago_y_boleto(self, peli, hora, asiento_cod):
        for a in self.asientos:
            if a.codigo == asiento_cod:
                a.ocupado = True
        
        # Guardamos la venta en un archivo de texto
        with open("registro_ventas.txt", "a") as f:
            f.write(f"Venta: {peli} | Hora: {hora} | Asiento: {asiento_cod}\n")
        return True