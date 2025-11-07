class Busca_Religion:
    def __init__(self, ArbolReligiones):
        self.arbol = ArbolReligiones

    def Busca_Criterios(self, **criterios):
        resultados = []

        for religion in self.arbol._religiones.values():
            cumple_criterios = True

            if 'Region' in criterios:
                if criterios['Region'].lower() not in religion._region_origen.lower():
                    cumple_criterios = False

            if 'anho_minimo' in criterios:
                if religion.año_fundacion < criterios['anho_minimo']:
                    cumple_criterios = False

            if 'anho_maximo' in criterios:
                if religion.año_fundacion > criterios['anho_maximo']:
                    cumple_criterios = False

            if 'Area_Influencia' in criterios:
                area_encontrada = False
                for area in religion._areas_influencia:
                    if criterios['Area_Influencia'].lower() in area.lower():
                        area_encontrada = True
                        break
                if not area_encontrada:
                    cumple_criterios = False

            if 'nombre_contiene' in criterios:
                if criterios['nombre_contiene'].lower() not in religion.nombre.lower():
                    cumple_criterios = False

            if cumple_criterios:
                resultados.append(religion)

        return resultados

    def Imprime_Datos(self, resultados):
        if not resultados:
            print("Bajo estos criterios, no se encuentran resultados. Lo siento!")
            return

        print(f"\n=== RESULTADOS DE BÚSQUEDA ({len(resultados)} encontradas) ===")
        for i, religion in enumerate(resultados, 1):
            print(f"{i}. {religion.nombre} - Fundada: {religion.año_fundacion} - Región: {religion._region_origen}")