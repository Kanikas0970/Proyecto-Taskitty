class Tarea:
    def __init__(self,fecha,hora,cumplida,pomodoro_asociado):
        self.fecha=fecha
        self.hora=hora
        self.cumplida=cumplida
        self.pomodoro_asociado=pomodoro_asociado

    def marcar_como_cumplida(self):
        self.cumplida=True
    def marcar_como_no_cumplida(self):
        self.cumplida=False
    def validar_pomodoro(self, pomodoro):
        self.pomodoro_asociado=pomodoro
