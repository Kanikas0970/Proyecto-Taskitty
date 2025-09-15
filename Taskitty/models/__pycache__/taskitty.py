class Taskitty:
    def __init__(self,nombre,nivel,exp,saciedad,estado,evoluciones,decoraciones):
        self.nombre=nombre
        self.nivel=nivel
        self.exp=exp
        self.saciedad=saciedad
        self.estado=estado
        self.evoluciones=evoluciones
        self.decoraciones=decoraciones

    def ganar_exp(self,exp_ganada):
        self.exp+=exp_ganada
        if self.exp>=100:
            self.nivel+=1
            self.exp-=100
            return True
        return False

    def usar_pomodoro(self, duracion=25, descanso=5, completada=True):
        # Esta función es para usar el Pomodoro y que el usuario vaya ganando experiencia, y el gato saciedad.
    
        print(f"Iniciando sesión Pomodoro de {duracion} minutos...")
            # Comienza la sesión que en pantalla se debería mostrar como un temporizador.
        if completada:
            
            print(f"¡Sesión completada! Tomate un descanso de {descanso} minutos.")  
            # Una vez que se complete el tiempo, se le dará al usuario un descanso.
            self.ganar_exp(10)  # Gana experiencia por estudiar.
            self.saciedad += 5  # Aumenta la saciedad como recompensa emocional.
            if self.saciedad > 50:
                self.saciedad = 50  # Limita el valor máximo de saciedad.
        
                self.cambiar_estado()  # Actualiza el estado emocional según la nueva saciedad.
                print(f"Saciedad actual: {self.saciedad}")
                print(f"Estado actual: {self.estado}")
    
        else:
                # Si el usuario interrumpe la sesión, no se otorga experiencia ni saciedad.
                print("Sesión interrumpida. No se otorga experiencia ni saciedad.")
                self.cambiar_estado()# Aún se actualiza el estado por si la saciedad estaba baja
                print(f"Estado actual: {self.estado}")


    def cambiar_estado(self):
        if self.saciedad >= 35:
            self.estado = "Feliz"
        elif 15 <= self.saciedad < 35:
            self.estado = "Neutral"
        else:
            self.estado = "Triste"

    def evolucionar(self):
        #En este metodo declaramos lo que vendrian a ser las evoluciones del taskitty
        #Fase Recien nacido: Cuando el usuario inicia el juego por primera vez
        elif self.nivel < 3:
            self.fase = "bebé"


        # Fase inicial: bebé
        if self.nivel < 3:
            self.fase = "bebé"

        # Fase intermedia: joven
        elif self.nivel < 6:
            self.fase = "joven"

            # Fase avanzada: adulto con evolución alternativa
        else:
            # Condición 1: Taskitty Zen
        if self.saciedad >= 45 and "planta" in self.decoraciones and self.nivel >= 6:
            self.fase = "Taskitty Zen"

            # Condición 2: Taskitty Hacker
        elif self.saciedad < 20 and "pantalla" in self.decoraciones and self.nivel >= 6:
            self.fase = "Taskitty Hacker"

            # Condición 3: Taskitty Artista
        elif 20 <= self.saciedad < 45 and "cuadro" in self.decoraciones and self.nivel >= 6:
            self.fase = "Taskitty Artista"

            # Condición 4: Taskitty Caótico
        elif self.saciedad < 10 and len(self.decoraciones) == 0 and self.nivel >= 6:
            self.fase = "Taskitty Caótico"

        # Evolución estándar si no se cumple ninguna alternativa
        else:
            self.fase = "adulto"

        print(f"{self.nombre} ha evolucionado a la fase: {self.fase}")
        