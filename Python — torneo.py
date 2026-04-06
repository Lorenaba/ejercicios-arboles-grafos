class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None


class BST:
    def __init__(self):
        self.raiz = None

    def insertar(self, valor):
        self.raiz = self._insertar(self.raiz, valor)

    def _insertar(self, nodo, valor):
        if nodo is None:
            return Nodo(valor)
        if valor < nodo.valor:
            nodo.izquierda = self._insertar(nodo.izquierda, valor)
        elif valor > nodo.valor:
            nodo.derecha = self._insertar(nodo.derecha, valor)
        return nodo

    def buscar(self, valor):
        return self._buscar(self.raiz, valor)

    def _buscar(self, nodo, valor):
        if nodo is None or nodo.valor == valor:
            return nodo
        if valor < nodo.valor:
            return self._buscar(nodo.izquierda, valor)
        return self._buscar(nodo.derecha, valor)

    # InOrder: recorre izq → raíz → der (resultado ordenado)
    def inorder(self, nodo="__raiz__"):
        if nodo == "__raiz__":
            nodo = self.raiz
        if nodo:
            yield from self.inorder(nodo.izquierda)
            yield nodo.valor
            yield from self.inorder(nodo.derecha)

    # MÉTODOS DEL EJERCICIO 

    def minimo(self):
        nodo = self.raiz
        if nodo is None:
            return None
        
        while nodo.izquierda:
            nodo = nodo.izquierda
        
        return nodo.valor

    def maximo(self):
        nodo = self.raiz
        if nodo is None:
            return None
        
        while nodo.derecha:
            nodo = nodo.derecha
        
        return nodo.valor

    def top_n(self, n):
        resultado = []

        def recorrido_inverso(nodo):
            if nodo is None or len(resultado) >= n:
                return
            
            recorrido_inverso(nodo.derecha)
            
            if len(resultado) < n:
                resultado.append(nodo.valor)
            
            recorrido_inverso(nodo.izquierda)

        recorrido_inverso(self.raiz)
        return resultado



# PRUEBA

torneo = BST()
puntos = [3200, 4100, 1800, 5000, 2700, 3900, 4600]

for p in puntos:
    torneo.insertar(p)

print("Mínimo:", torneo.minimo())    # → 1800
print("Máximo:", torneo.maximo())    # → 5000
print("Top 3:",  torneo.top_n(3))    # → [5000, 4600, 4100]