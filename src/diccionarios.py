from collections import Counter,defaultdict


def sustituye_palabras(texto: str, diccionario: dict[str, str]) -> str:
    """Sustituye en el texto las palabras que aparecen en el diccionario como claves por sus valores asociados.

    Parámetros:
        texto: Texto en el que se van a sustituir las palabras.
        diccionario: Diccionario con las palabras a sustituir como claves y las palabras sustitutas como valores.

    Devuelve:
        Texto resultante de las sustituciones.
    """
    lista_de_palabras_transformadas = []
    for c in texto.split(): 
        if c in diccionario.keys():
            lista_de_palabras_transformadas.append(diccionario[c])
        else:
            lista_de_palabras_transformadas.append(c)
    frase = " ".join(lista_de_palabras_transformadas)
    return frase


def indexa_por_iniciales(texto: str) -> dict[str, set[str]]:
    """
    Construye un diccionario que indexa las distintas palabras del texto
    (pasado a minúsculas) por sus iniciales.
    
    Parámetros:
        texto: Texto del que se van a extraer las palabras.
    
    Devuelve:
        Diccionario que asocia a cada inicial el conjunto de palabras
         que comienzan por dicha inicial.
    
    """
    nuevo_texto = []
    text = ""
    for c in texto.split():
        nuevo_texto.append(c.lower())
    text = " ".join(nuevo_texto)
    diccionario = defaultdict(set)
    for palabra in text.split():
        diccionario[palabra[0]].add(palabra)
    return diccionario
                   

def construye_frecuencias_bigramas(texto: str) -> dict[str, float]:
    """
    Construye un diccionario con las frecuencias normalizadas de cada bigrama 
    en el texto dado, ignorando mayúsculas y minúsculas.

    Un bigrama es una secuencia de dos letras consecutivas en el texto.

    Cada frecuencia estará contenida entre 0 y 1.
    
    Parámetros:
        texto: Texto del que se van a contar los bigramas.
    Devuelve:
        Diccionario que asocia a cada bigrama su frecuencia normalizada en el texto.
    """
    texto_en_min = texto.lower()
    lista_de_bigramas = []
    for c in range(len(texto_en_min)-1):
        if texto_en_min[c].isalpha() and texto_en_min[c+1].isalpha():
            bigrama = texto_en_min[c] + texto_en_min[c+1]
            lista_de_bigramas.append(bigrama)  
    contador = Counter(lista_de_bigramas)
    total_de_bigramas = sum(contador.values())
    for x,y in contador.items():
        contador[x] = y/total_de_bigramas
    return contador




def calcula_distancia_media_frecuencias(freq1: dict[str, float], freq2: dict[str, float]) -> float:
    """
    Calcula la distancia media entre las frecuencias normalizadas
    representadas por dos diccionarios de frecuencias.

    Parámetros:
        freq1: Primer diccionario de frecuencias.
        freq2: Segundo diccionario de frecuencias.

    Devuelve:
        Distancia media entre los dos vectores de frecuencias, o 0.0 si ambos diccionarios están vacíos.
    """
    resultado = 0
    if freq1 == {} and freq2 == {}:
        return resultado 
    total = set() 
    for q in freq1:
            total.add(q)
    for t in freq2:
            total.add(t) 
    for c in total:
        resultado += abs(freq1.get(c,0) - freq2.get(c,0))
    resultado = resultado / len(total)
    return resultado


def identifica_idioma(textos_ejemplo: dict[str, str], texto_a_identificar: str) -> str:
    """
    Identifica el idioma de un texto comparando sus frecuencias de bigramas
    con las frecuencias de bigramas de textos de ejemplo en distintos idiomas.

    Parámetros:
        textos_ejemplo: Diccionario que asocia a cada idioma (por ejemplo 'es') un texto de ejemplo en ese idioma.
        texto_a_identificar: Texto cuyo idioma se quiere identificar.

    Devuelve:
        El idioma identificado del texto.
    """
    biagramas_a_ident = construye_frecuencias_bigramas(texto_a_identificar)
    bigramas = {}
    for c in textos_ejemplo:
        cons = construye_frecuencias_bigramas(textos_ejemplo[c])
        bigramas[c] = cons
    lista = [] 
    for t in bigramas:
        distancias = calcula_distancia_media_frecuencias(bigramas[t],biagramas_a_ident)
        lista.append((distancias,t))
    resultado = min(lista)
    return resultado[1]






