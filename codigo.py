"""
Reto de Algoritmos: Rescate de Datos Críticos en una Infraestructura Comprometida

Archivo: C1_Nombre_Apellido.py

Solución orientada a objetos.
"""

class ProyectoRescate:
    def __init__(self):
        self.objetivo = (
            "Rescatar todos los datos médicos críticos de los servidores afectados en un máximo de 120 minutos,\n"
            "garantizando la integridad de la información y comunicando oportunamente a dirección, clientes y equipo legal,\n"
            "para minimizar el impacto del ataque y preparar un plan de contingencia."
        )
        self.cronograma = (
            "A: Identificar servidores afectados (15 min)\n"
            "    |\n"
            "B: Priorizar datos críticos (20 min)\n"
            "    |\n"
            "C: Activar protocolo de recuperación (10 min)\n"
            "    |\n"
            "D: Asignar técnicos a servidores (5 min)\n"
            "    |\n"
            "E: Recuperar datos de servidor 1 (30 min)\n"
            "    |\n"
            "F: Recuperar datos de servidor 2 (25 min)\n"
            "    |\n"
            "G: Validar integridad de datos recuperados (15 min)\n"
            "    |\n"
            "+----------------+----------------+----------------+----------------+\n"
            "|                |                |                |                |\n"
            "H: Informe (10)  I: Clientes (20) J: Legal (15)    K: Contingencia (25)"
        )
        self.tecnicos_disponibles = 3
        self.tareas = [
            {"id": "A", "nombre": "Identificar servidores afectados", "duracion": 15, "tecnicos": 1},
            {"id": "B", "nombre": "Priorizar datos críticos", "duracion": 20, "tecnicos": 1},
            {"id": "C", "nombre": "Activar protocolo de recuperación", "duracion": 10, "tecnicos": 1},
            {"id": "D", "nombre": "Asignar técnicos a servidores", "duracion": 5, "tecnicos": 1},
            {"id": "E", "nombre": "Recuperar datos de servidor 1", "duracion": 30, "tecnicos": 1},
            {"id": "F", "nombre": "Recuperar datos de servidor 2", "duracion": 25, "tecnicos": 1},
            {"id": "G", "nombre": "Validar integridad de datos recuperados", "duracion": 15, "tecnicos": 1},
            {"id": "H", "nombre": "Generar informe preliminar para dirección", "duracion": 10, "tecnicos": 1},
            {"id": "I", "nombre": "Comunicar a clientes afectados", "duracion": 20, "tecnicos": 1},
            {"id": "J", "nombre": "Coordinar con equipo legal", "duracion": 15, "tecnicos": 1},
            {"id": "K", "nombre": "Preparar plan de contingencia", "duracion": 25, "tecnicos": 1},
        ]
        self.secuencia = [
            ["A"], ["B"], ["C"], ["D"], ["E"], ["F"], ["G"], ["H", "I", "J", "K"]
        ]
        self.plan_comunicacion = (
            "- Comunicación interna inmediata a dirección tras validación de datos (tarea H).\n"
            "- Comunicación externa a clientes afectados tras validación (tarea I).\n"
            "- Coordinación con equipo legal para cumplimiento normativo (tarea J).\n"
            "- Actualización periódica a todos los stakeholders cada 30 minutos."
        )

    def mostrar_objetivo(self):
        print("=== Objetivo del Proyecto ===")
        print(self.objetivo)

    def mostrar_cronograma(self):
        print("\n=== Diagrama de Flujo del Cronograma ===")
        print(self.cronograma)

    def mostrar_nivelacion(self):
        print("\n=== Nivelación de Recursos ===")
        print(f"Técnicos disponibles: {self.tecnicos_disponibles}")
        print("Secuencia de tareas y asignación:")
        for paso in self.secuencia:
            print(" -> ".join(paso))

    def mostrar_comunicacion(self):
        print("\n=== Plan de Comunicación de Crisis ===")
        print(self.plan_comunicacion)

    def resumen(self):
        self.mostrar_objetivo()
        self.mostrar_cronograma()
        self.mostrar_nivelacion()
        self.mostrar_comunicacion()

if __name__ == "__main__":
    proyecto = ProyectoRescate()
    proyecto.resumen()
