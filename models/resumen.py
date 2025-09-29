class resumen:
    def __init__(self,pdf_ruta,notas,resaltados,ciclos_completados,tiempo_total):
        self.pdf_ruta=pdf_ruta
        self.notas=notas
        self.resaltados=resaltados
        self.ciclos_completados=ciclos_completados
        self.tiempo_total=tiempo_total

    def agregar_nota(self,nota):
        self.notas.append(nota)

    def resaltar(self,texto):
        self.resaltados.append(texto)#Para agregar textos a una lista, no va a RESALTAR literalmente como si fuera un marcador, Coherencia TOMAS!

    def mostrar(self):
        print("Resumen del día:")
        print(f"Ciclos completados: {self.ciclos_completados}")
        print(f"Tiempo total: {self.tiempo_total} minutos")
        print("\nNotas:")
        for nota in self.notas:
            print(f"- {nota}")
            print("\n Resaltados:")
        for texto in self.resaltados:
            print(f"* {texto}")

    def registrar_pomodoro(self, pomodoro):#Registramos los datos necesarios para el pomodoro
        self.ciclos_completados += pomodoro.ciclo
        self.tiempo_total += pomodoro.tiempo_usado