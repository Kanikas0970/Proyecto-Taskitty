class Pomodoro:
    def __init__(self,trabajo,descanso_corto=5,descanso_largo=15,ciclo,tiempo_usado):
        self.trabajo=trabajo
        self.descanso_corto=descanso_corto
        self.descanso_largo=descanso_largo
        self.ciclo=ciclo
        self.tiempo_usado=tiempo_usado
    def iniciar(self):
        