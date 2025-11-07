def Imprime_Datos_relig(Religions):
    if not Religions:
        print("*RELIGION NO ENCONTRADA*")
        return

    print(f"{'=' * 60}")
    print(f"DATOS COMPLETOS: {Religions.nombre.upper()}")
    print(f"{'=' * 60}")
    print(f" Año de Fundación: {Religions.año_fundacion}")
    print(f" Región de Origen: {Religions._region_origen}")

    if Religions.deidades:
        print(f" Deidades: {', '.join(Religions.deidades)}")

    if Religions._libros_sagrados:
        print(f" Libros Sagrados: {', '.join(Religions._libros_sagrados)}")

    if Religions._descripcion:
        print(f" Descripción: {Religions._descripcion}")

    if Religions._areas_influencia:
        print(f"Áreas de Influencia: {', '.join(Religions._areas_influencia)}")

    if Religions.religion_predecesora:
        print(f"Deriva de: {Religions.religion_predecesora.nombre}")

    if Religions.religiones_derivadas:
        derivadas = [r.nombre for r in Religions.religiones_derivadas]
        print(f"  Influenció a: {', '.join(derivadas)}")

    print(f"{'=' * 60}")