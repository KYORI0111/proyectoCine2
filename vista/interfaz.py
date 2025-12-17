# vista/interfaz.py

class PantallaCine:
    def mostrar_mensaje(self, mensaje):
        print(f"\n[SISTEMA]: {mensaje}")

    def solicitar_dato(self, pregunta):
        return input(f"> {pregunta}: ")

    def imprimir_ticket(self, peli_obj, hora, asiento):
        print("\n" + "="*35)
        print("         TICKET DE CINE")
        print("="*35)
        print(f" PELÍCULA: {peli_obj.titulo}")
        print(f" GÉNERO  : {peli_obj.genero}")
        print(f" CLASIF. : {peli_obj.clasificacion}")
        print(f" HORARIO : {hora}")
        print(f" ASIENTO : {asiento}")
        print("="*35)
        print("   ¡Disfrute la función!")