class Pomodoro:
    def __init__(self,trabajo=25,descanso_corto=5,descanso_largo=15,ciclo,tiempo_usado):
        self.trabajo=trabajo#dejando en claro que la sesion activa del pomodoro es de 25 min
        self.descanso_corto=descanso_corto
        self.descanso_largo=descanso_largo
        self.ciclo=ciclo
        self.tiempo_usado=tiempo_usado
    def iniciar(self):
        while self.ciclo < 4:#colocamos un while que nos va a servir para comenzar los ciclos del pomodoro, poniendo como base 4 ciclos con descansos de por medio
            print(f"Iniciando ciclo {self.ciclo + 1}: trabajo por {self.trabajo} minutos")
            self.tiempo_usado += self.trabajo#Vamos haciendo que se vaya acumulando el tiempo que se utiliza el pomodoro
            self.ciclo += 1#El cliclo se incremente
            if self.ciclo % 4 == 0:#Condicional para determinar si se completo bien las 4 sesiones por ende se da un descanso largo
                print(f"Descanso largo de {self.descanso_largo} minutos")
                self.tiempo_usado += self.descanso_largo
            else:#sino se da un descanso corto
                print(f"Descanso corto de {self.descanso_corto} minutos")
                self.tiempo_usado += self.descanso_corto
    def obtener_resumen(self):#metodo que devuelve un pequeño resumen de cuantos ciclos se completaron y el tiempo total del uso del pomodoro
        return {
        "ciclos_completados": self.ciclo
        "tiempo_total": self.tiempo_usado
        }
        