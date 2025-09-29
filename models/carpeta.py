class carpeta:
    def __init__(self,nombre,subcarpeta,recursos):
        self.nombre=nombre
        self.subcarpeta=subcarpeta
        self.recursos=recursos
    
    def agregar_recurso(self,recurso):
        self.recursos.append(recurso)
        if isinstance(recurso, (Flashcard, Resumen)):
            self.recursos.append(recurso)
        else:
            print("Recurso invalido(solo resumenes y flashcards)")

    def agregar_subcarpeta(self,subcarpeta):
        self.subcarpeta.append(subcarpeta)

    def mostrar_recursos(self):
        print(f"Carpeta: {self.nombre}")
        for recurso in self.recursos:
            if isinstance(recurso, Flashcard):
                print(f"Flashcard: {recurso.frente}")
            elif isinstance(recurso, Resumen):
                print(f"Resumen: {recurso.ciclos_completados} ciclos, {recurso.tiempo_total} min")
    
    def obtener_flashcards(self):#Metodos para filtrar la busqueda de recursos y metodos(Posiblemente lo borre)
        return [r for r in self.recursos if isinstance(r, Flashcard)]
    def obtener_resumenes(self):
        return [r for r in self.recursos if isinstance(r, Resumen)]