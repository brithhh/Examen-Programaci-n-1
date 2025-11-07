class ArbolReligiones:
    def __init__(self):
        self._religiones = {}
        self._raices = []

    def agregar_religion(self, religion, predecesora=None):
        self._religiones[religion.nombre] = religion

        if predecesora:
            predecesora.agregar_religion_derivada(religion)
        else:
            self._raices.append(religion)

    def buscar_religion(self, nombre):
        return self._religiones.get(nombre)

    def imprimir_arbol_completo(self):
        print("++++ ÁRBOL GENEALÓGICO SOBRE RELIGIONES ++++")
        for raiz in self._raices:
            self._imprimir_arbol_recursivo(raiz, 0)

    def _imprimir_arbol_recursivo(self, religion, nivel):
        indentacion = "  " * nivel
        print(f"{indentacion} {religion.nombre} ({religion.año_fundacion})")

        for derivada in religion.religiones_derivadas:
            self._imprimir_arbol_recursivo(derivada, nivel + 1)

    def imprimir_arbol_parcial(self, nombre_religion):
        religion = self.buscar_religion(nombre_religion)
        if religion:
            print(f"=== ÁRBOL GENEALÓGICO DE {religion.nombre.upper()} ===")

            # Imprimir predecesoras
            actual = religion
            predecesoras = []
            while actual.religion_predecesora:
                predecesoras.append(actual.religion_predecesora)
                actual = actual.religion_predecesora

            if predecesoras:
                print("Predecesoras:")
                for pred in reversed(predecesoras):
                    print(f"   {pred.nombre}")

            print(f"   {religion.nombre}  ACTUAL")

            # Imprimir sucesoras
            if religion.religiones_derivadas:
                print("Religiones derivadas:")
                for derivada in religion.religiones_derivadas:
                    print(f"   {derivada.nombre}")
        else:
            print("Religión no encontrada")

    @property
    def religiones(self):
        return self._religiones