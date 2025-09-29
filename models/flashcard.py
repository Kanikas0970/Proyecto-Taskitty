class flashcard:
    def __init__(self.frente,reverso,cajasrs,ultima_revision):
        self.frente=frente
        self.reverso=reverso
        self.cajasrs=cajasrs
        self.ultima_revision=ultima_revision
    
    def revisar(self):#Este metodo registra una revision y actualiza la fecha
        from datetime import datetime
        self.ultima_revision=datetime.now()
        if respuesta_correcta:
            if self.cajasrs < 5:
                self.mover_caja()
            else:
              self.cajasrs=max(1, self.cajasrs - 1)      

    def mover_caja(self):
        self.cajasrs = min(self.cajasrs + 1, 5)#Suponiendo que son 5 cajas maximo
    
    def mostrar(self):
        print(f"Frente: {self.frente}")
        input("Presiona Enter para ver el reverso...")
        print(f"Reverso: {self.reverso}")
