class calendario:
    def __init__(self,rachas,horarios_fijos,eventos):
        self.rachas=rachas
        self.horarios_fijos=horarios_fijos
        self.eventos=eventos
    
    def registrar_evento(self):
        nuevo_evento = {
            "titulo": titulo,
            "fecha": fecha,
            "hora": hora
        }
        self.eventos.append(nuevo_evento)

    def registrar_racha(self):
        nueva_racha = {
            "descripcion": descripcion,
            "inicio": inicio,
            "fin": fin
        }

    def mostrar_mes(self):
        for evento in self.eventos:
            print(f"Evento: {evento['titulo']} en {evento['fecha']} a las {evento['hora']}")
        for racha in self.rachas:
            print(f"Racha: {racha['descripcion']} desde {racha['inicio']} hasta {racha['fin']}")
        for horario in self.horarios_fijos:
            print(f"Horario Fijo: {horario['descripcion']} todos los {horario['dia_semana']} a las {horario['hora']}")    
    
    def registrar_horario_fijo(self, descripcion, dia_semana, hora):
        nuevo_horario = {
            "descripcion": descripcion,
            "dia_semana": dia_semana,
            "hora": hora
        }
        self.horarios_fijos.append(nuevo_horario)