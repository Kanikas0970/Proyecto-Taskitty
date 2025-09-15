class objetivo:
    def __init__(self, titulo,lista_de_tareas):
        self.titulo=titulo
        self.lista_de_tareas=lista_de_tareas
    
    def agregar_tarea(self, tarea):
        self.lista_de_tareas.append(tarea)#usamos append para agregar la tarea a la lista de tareas del usuario

    def eliminar_tarea(self, tarea): 
        if tarea in self.lista_de_tareas:#un condicional para primero que nada la tarea a borrar exista
            self.lista_de_tareas.remove(tarea)#usamos remove para eliminar la tarea de la lista de tareas
            print(f"Tarea eliminada: {tarea}")#Imprimirmos en pantalla que la tarea fue eliminada
        else:
            print("La tarea no existe en la lista.")#si no existe la tarea imprimimos en pantalla que no existe

    def mostrar_tareas(self):#Metodo extra que agregue yo que es para mostrar las tareas que existen (sujeto a eliminacion)
        for tarea in self.lista_de_tareas:
            print(tarea)