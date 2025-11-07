from Religion import Religion
from ArbolReligiones import ArbolReligiones
from Busca_Relig import Busca_Religion
from Imprime_Datos_relig import Imprime_Datos_relig


def main():
    arbol = ArbolReligiones()
    buscador = Busca_Religion(arbol)

    # Crear religiones con parámetros consistentes
    judaismo = Religion(
        Nombre="Judaísmo",
        anho_fundacion=-2000,
        deidades=["Yahweh"],
        descripcion="Religión monoteísta basada en la Torá",
        libros_sagrados=["Torá", "Talmud"],
        region_origen="Medio Oriente",
        areas_influencia=["Israel", "Diáspora judía"]
    )

    cristianismo = Religion(
        Nombre="Cristianismo",
        anho_fundacion=30,
        deidades=["Dios Padre", "Jesucristo", "Espíritu Santo"],
        descripcion="Religión basada en las enseñanzas de Jesús de Nazaret",
        libros_sagrados=["Biblia"],
        region_origen="Medio Oriente",
        areas_influencia=["Europa", "América", "África"]
    )

    islam = Religion(
        Nombre="Islam",
        anho_fundacion=610,
        deidades=["Alá"],
        descripcion="Religión monoteísta basada en el Corán",
        libros_sagrados=["Corán"],
        region_origen="Península Arábiga",
        areas_influencia=["Medio Oriente", "Norte de África", "Sureste Asiático"]
    )

    # Agregar más religiones para mejor demostración
    catolicismo = Religion(
        Nombre="Catolicismo",
        anho_fundacion=1054,
        deidades=["Dios Padre", "Jesucristo", "Espíritu Santo"],
        descripcion="Rama del cristianismo liderada por el Papa",
        libros_sagrados=["Biblia"],
        region_origen="Roma",
        areas_influencia=["Europa", "América Latina"]
    )

    protestantismo = Religion(
        Nombre="Protestantismo",
        anho_fundacion=1517,
        deidades=["Dios Padre", "Jesucristo", "Espíritu Santo"],
        descripcion="Rama del cristianismo que surge de la Reforma",
        libros_sagrados=["Biblia"],
        region_origen="Alemania",
        areas_influencia=["Europa del Norte", "América del Norte"]
    )

    # Construir el árbol genealógico
    arbol.agregar_religion(judaismo)
    arbol.agregar_religion(cristianismo, judaismo)
    arbol.agregar_religion(islam, judaismo)
    arbol.agregar_religion(catolicismo, cristianismo)
    arbol.agregar_religion(protestantismo, cristianismo)

    # Demostración de funcionalidades
    print("1. ÁRBOL COMPLETO:")
    arbol.imprimir_arbol_completo()

    print("" + "=" * 50)
    print("2. ÁRBOL PARCIAL (Cristianismo):")
    arbol.imprimir_arbol_parcial("Cristianismo")

    print("" + "=" * 50)
    print("3. BÚSQUEDA POR CRITERIOS (Medio Oriente):")
    resultados = buscador.Busca_Criterios(Region="Medio Oriente")
    buscador.Imprime_Datos(resultados)

    print("" + "=" * 50)
    print("4. BÚSQUEDA POR AÑO (Después del año 0):")
    resultados2 = buscador.Busca_Criterios(anho_minimo=0)
    buscador.Imprime_Datos(resultados2)

    print("" + "=" * 50)
    print("5. DATOS COMPLETOS DE UNA RELIGIÓN:")
    Imprime_Datos_relig(cristianismo)

    print("" + "=" * 50)
    print("6. BÚSQUEDA DE RELIGIÓN ESPECÍFICA:")
    religion_buscada = arbol.buscar_religion("Islam")
    if religion_buscada:
        Imprime_Datos_relig(religion_buscada)
    else:
        print("Religión no encontrada")


if __name__ == "__main__":
    main()