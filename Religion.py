class Religion:
    def __init__(self, Nombre, anho_fundacion, deidades=None, descripcion="", libros_sagrados=None,
                 region_origen="", areas_influencia=None):

        if not Nombre or not isinstance(Nombre, str):
            raise ValueError("El nombre es obligatorio y debe ser texto")
        if not isinstance(anho_fundacion, int):
            raise ValueError("El año de fundación debe ser un número entero")

        self._Nombre = Nombre
        self._anho_fundacion = anho_fundacion
        self._deidades = deidades or []
        self._descripcion = descripcion
        self._libros_sagrados = libros_sagrados or []
        self._region_origen = region_origen
        self._areas_influencia = areas_influencia or []
        self._religiones_derivadas = []
        self._religion_predecesora = None

    @property
    def nombre(self):
        return self._Nombre

    @property
    def año_fundacion(self):
        return self._anho_fundacion

    @property
    def deidades(self):
        return self._deidades.copy()

    @property
    def region_origen(self):
        return self._region_origen

    @property
    def areas_influencia(self):
        return self._areas_influencia.copy()

    def agregar_religion_derivada(self, religion):
        if not isinstance(religion, Religion):
            raise ValueError("Debe ser una instancia de Religion")
        self._religiones_derivadas.append(religion)
        religion._religion_predecesora = self

    @property
    def religiones_derivadas(self):
        return self._religiones_derivadas.copy()

    @property
    def religion_predecesora(self):
        return self._religion_predecesora