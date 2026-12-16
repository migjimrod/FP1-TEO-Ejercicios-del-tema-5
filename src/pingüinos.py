from collections import namedtuple,defaultdict
import csv

Penguin = namedtuple("Penguin", [
    "species",           # Especie del pingüino (Adelie, Chinstrap, Gentoo)
    "island",            # Isla donde fue observado (Torgersen, Biscoe, Dream)
    "bill_length_mm",    # Longitud del pico en milímetros
    "bill_depth_mm",     # Profundidad (grosor) del pico en milímetros
    "flipper_length_mm", # Longitud de la aleta (alas) en milímetros
    "body_mass_g",       # Masa corporal en gramos
    "sex",               # Sexo del ejemplar (male, female o NA)
    "year"               # Año en el que se tomó la muestra (2007–2009)
])

def lee_pingüinos(ruta_archivo: str) -> list[Penguin]:
    """
    Lee un archivo CSV con datos de pingüinos y devuelve una lista de
    tuplas Penguin con la información de cada pingüino.

    Parámetros:
    ruta_archivo (str): Ruta al archivo CSV que contiene los datos.

    Devuelve:
    list[Penguin]: Lista de tuplas Penguin con los datos leídos del archivo.
    """    
    with open(ruta_archivo, 'r') as f:
        pingüinos = []
        lector = csv.reader(f)
        next(f)  
        for species, island, bill_length_mm, bill_depth_mm, flipper_length_mm, body_mass_g, sex, year in lector:
            pingüino = Penguin(
                species=species,
                island=island,
                bill_length_mm=float(bill_length_mm) if bill_length_mm != "NA" else None,
                bill_depth_mm=float(bill_depth_mm) if bill_depth_mm != "NA" else None,
                flipper_length_mm=int(flipper_length_mm) if flipper_length_mm != "NA" else None,
                body_mass_g=int(body_mass_g) if body_mass_g != "NA" else None,
                sex=sex,
                year=int(year) if year != "NA" else None
            )
            pingüinos.append(pingüino)
        return pingüinos
    
def cuenta_pingüinos_por_especie(pingüinos: list[Penguin]) -> dict[str, int]:
    """
    Cuenta el número de pingüinos por especie.

    Parámetros:
    pingüinos (list[Penguin]): Lista de tuplas Penguin con los datos de los pingüinos.

    Devuelve:
    dict[str, int]: Diccionario que asocia cada especie de pingüino con su conteo.
    """
    especies = defaultdict(int)
    for c in pingüinos:
        especies[c.species]+=1
    return especies


def calcula_media_masa_corporal_por_especie(pingüinos: list[Penguin]) -> dict[str, float]:
    """
    Calcula la masa corporal media de los pingüinos por especie.

    Parámetros:
    pingüinos (list[Penguin]): Lista de tuplas Penguin con los datos de los pingüinos.

    Devuelve:
    dict[str, float]: Diccionario que asocia cada especie de pingüino con su masa corporal media.
    """
    especies = cuenta_pingüinos_por_especie(pingüinos)
    mass = defaultdict(float)
    suma_de_masas = defaultdict(int)
    pinguinos_None = defaultdict(int)
    pinguinos_sin_none = defaultdict(int)
    for c in pingüinos:
        if c.body_mass_g != None:
            suma_de_masas[c.species] += c.body_mass_g
        else:
            pinguinos_None[c.species] += 1
    for c in especies:
        pinguinos_sin_none[c] = (especies[c]-pinguinos_None[c])
    for x in suma_de_masas:
        resultado = suma_de_masas[x]/ pinguinos_sin_none[x]
        mass[x] = resultado 
    return mass



def calcula_minimo_maximo_pico_por_especie(pingüinos: list[Penguin]) -> dict[str, tuple[float, float]]:
    """
    Calcula la longitud mínima y máxima del pico de los pingüinos por especie.

    Parámetros:
    pingüinos (list[Penguin]): Lista de tuplas Penguin con los datos de los pingüinos.

    Devuelve:
    dict[str, tuple[float, float]]: Diccionario que asocia cada especie de pingüino con una tupla
                                    que contiene la longitud mínima y máxima del pico.
    """
    picos_especies = defaultdict(list)
    picos_final = {}
    for c in pingüinos:
        if c.bill_length_mm != None:
            picos_especies[c.species].append(c.bill_length_mm)
    for x in picos_especies:
        picos_final[x] = (min(picos_especies[x]),max(picos_especies[x]))
    return picos_final


def cuenta_pingüinos_por_especie_filtro(pingüinos: list[Penguin], filtra_isla: str | None = None) -> dict[str, int]:
    """
    Cuenta el número de pingüinos por especie, opcionalmente filtrando por isla.

    Parámetros:
    pingüinos (list[Penguin]): Lista de tuplas Penguin con los datos de los pingüinos.
    filtra_isla (str, opcional): Nombre de la isla para filtrar los pingüinos. Si es None, no se aplica filtro.
    
    Devuelve:
    dict[str, int]: Diccionario que asocia cada especie de pingüino con su conteo.
    """
    # TODO: Implementar la función
    pass

def calcula_media_masa_corporal_por_especie_filtro(pingüinos: list[Penguin], filtra_isla: str | None = None) -> dict[str, float]:
    """
    Calcula la masa corporal media de los pingüinos por especie, opcionalmente filtrando por isla.

    Parámetros:
    pingüinos (list[Penguin]): Lista de tuplas Penguin con los datos de los pingüinos.
    filtra_isla (str, opcional): Nombre de la isla para filtrar los pingüinos. Si es None, no se aplica filtro.
    
    Devuelve:
    dict[str, float]: Diccionario que asocia cada especie de pingüino con su masa corporal media.
    """
    # TODO: Implementar la función
    pass

def calcula_minimo_maximo_pico_por_especie_filtro(pingüinos: list[Penguin], filtra_isla: str | None = None) -> dict[str, tuple[float, float]]:
    """
    Calcula la longitud mínima y máxima del pico de los pingüinos por especie, opcionalmente filtrando por isla.

    Parámetros:
    pingüinos (list[Penguin]): Lista de tuplas Penguin con los datos de los pingüinos.
    filtra_isla (str, opcional): Nombre de la isla para filtrar los pingüinos. Si es None, no se aplica filtro.

    Devuelve:
    dict[str, tuple[float, float]]: Diccionario que asocia cada especie de
                                    pingüino con una tupla que contiene la longitud mínima y máxima del pico.
    """
    # TODO: Implementar la función
    pass
