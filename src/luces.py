from collections import defaultdict
from csv import reader
from datetime import datetime, date
from typing import NamedTuple

Luminaria = NamedTuple("Luminaria", [
    ("nombre", str),
    ("cantidad", int),
    ("potencia_w", float) # Potencia en vatios por unidad
])

def parsea_luminaria(cadena: str)->Luminaria:
    lista_str = cadena.split("-")
    nombre = lista_str[0].strip()
    cantidad = int(lista_str[1])
    potencia_w = float(lista_str[2])
    return Luminaria(nombre, cantidad, potencia_w)

def parsea_luminarias(str_luminaria:str)->list[Luminaria]:
    '''Arco_Gigante-10-120.0*Estrella_Polar-10-45.5'''
    result = []
    lista_str_lum = str_luminaria.split('*')
    for str in lista_str_lum:
        result.append(parsea_luminaria(str))
    return result
    
Iluminacion = NamedTuple("Iluminacion", [
    ("distrito", str),
    ("calle", str),
    ("tipo", str),
    ("fecha_inicio", date),
    ("fecha_fin", date),
    ("coste_base", float),
    ("luminarias", list[Luminaria])
])

def parsea_fecha(str_fecha: str)->date:
    return datetime.strptime(str_fecha, "%Y-%m-%d").date()


def lee_luces(ruta_fichero: str) -> list[Iluminacion]:
    '''Ejercicio 1'''
    result = []
    with open(ruta_fichero) as f:
        lector = reader(f, delimiter=";")
        next(lector)
        for distrito, calle, tipo, fecha_inicio, fecha_fin, coste_base, luminarias in lector:
            distrito = distrito.strip()
            calle = calle.strip()
            tipo = tipo.strip()
            fecha_inicio = parsea_fecha(fecha_inicio)
            fecha_fin = parsea_fecha(fecha_fin)
            coste_base = float(coste_base)
            luminarias = parsea_luminarias(luminarias)
            iluminacion = Iluminacion(distrito, calle, tipo, fecha_inicio, fecha_fin,
                                      coste_base, luminarias)
            result.append(iluminacion)
    return result


def potencia_calle(iluminacion: list[Luminaria]) -> float:
    result = 0.
    for l in iluminacion:
        result += l.cantidad * l.potencia_w
    return result

def potencia_total_de_distrito(luces: list[Iluminacion], barrio: str,
                               fecha_inicio: date|None = None) -> float:
    '''Ejercicio 2'''
    result = 0.
    filtrado = [luz for luz in luces 
                if luz.distrito == barrio and 
                (fecha_inicio is None or luz.fecha_inicio >= fecha_inicio)]
    for luz in filtrado:
        result += potencia_calle(luz.luminarias)
    return result




def distritos_con_todos_los_adornos(luces: list[Iluminacion],
                                    nombres_adornos: set[str]) -> set[str]:
    '''Ejercicio 3'''
    agregador = defaultdict(list)
    for i in luces:
        clave = i.distrito #editar
        agregador[clave].append(i)
        
    transformador = dict()
    for distrito, lista_luces in agregador.items():
        transformador[distrito] = adornos_instalados(lista_luces)

    filtrado = [distrito for distrito in transformador.keys() 
                if comprueba_nombres_adornos(nombres_adornos, transformador[distrito])]
    return set(filtrado)

def comprueba_nombres_adornos(nombres: set[str], adornos_distrito: set[str])->bool:
    result = True
    for nombre in nombres:
        if not nombre in adornos_distrito:
            result = False
            break
    return result

def adornos_instalados(luces: list[Iluminacion]) -> set[str]:
    result = list()
    for iluminacion in luces:
        result += [l.nombre for l in iluminacion.luminarias if l.cantidad > 0]
    return set(result)


def distrito_mas_inversion(luces: list[Iluminacion],
                           tipo_iluminacion: str|None = None) -> tuple[str, float]:
    '''Ejercicio 4'''
    filtrado = [luz for luz in luces if tipo_iluminacion is None or luz.tipo == tipo_iluminacion]
    agregador = defaultdict(list)
    for i in filtrado:
        clave = i.distrito #editar
        agregador[clave].append(i)
        
    transformador = dict()
    for distrito, lista_luces in agregador.items():
        transformador[distrito] = sum([l.coste_base for l in lista_luces])

    return max(transformador.items(), key = lambda tupla: tupla[1])


def ranking_variedad_normalizado_por_coste(luces: list[Iluminacion], tipo_iluminacion: str,
                                           n: int = 3) -> list[str]:
    '''Ejercicio 5'''
    filtrado = [i for i in luces if i.tipo == tipo_iluminacion]
    media_coste = media_coste_por_distrito(filtrado)
    indices = []
    for i in filtrado:
        variedad = len({l.nombre for l in i.luminarias})
        indice = variedad / media_coste[i.distrito]
        indices.append((i.calle, indice))
    ordenado = sorted(indices, key=lambda par: par[1], reverse=True)
    return [calle for calle, _ in ordenado[:n]]

def media_coste_por_distrito(luces: list[Iluminacion]) -> dict[str, float]:
    agregador = dict()
    for i in luces:
        clave = i.distrito #editar
        if clave in agregador:
            agregador[clave].append(i)
        else:
            agregador[clave] = [i]
    transformado = dict()
    for distrito, lista_luces in agregador.items():
        transformado[distrito] = sum([i.coste_base for i in lista_luces]) / len(lista_luces) #editar
    return transformado #editar


def coste_medio_diario_por_distrito(luces: list[Iluminacion],
                                    umbral_coste: float = 100.0) -> dict[str, float]:
    '''Ejercicio 6'''
    agregador = dict()
    for i in luces:
        clave = i.distrito #editar
        if clave in agregador:
            agregador[clave].append(i)
        else:
            agregador[clave] = [i]
    transformado = dict()
    for distrito, lista_luces in agregador.items():
        coste_medio = coste_medio_diario(lista_luces) #editar
        if coste_medio > umbral_coste:
            transformado[distrito] = coste_medio
    return transformado #editar

def coste_medio_diario(luces: list[Iluminacion]) -> float:
    coste_total = 0.
    dias_totales = 0
    for i in luces:
        coste_total += i.coste_base
        dias_totales += (i.fecha_fin - i.fecha_inicio).days
    return coste_total / dias_totales
