from collections import Counter, defaultdict
from csv import reader
from datetime import datetime, date
from typing import NamedTuple
from parsers import *

Compra = NamedTuple('Compra',
                    [('dni', str),
                     ('supermercado', str),
                     ('provincia', str),
                     ('fecha_llegada', datetime),
                     ('fecha_salida', datetime),
                     ('total_compra', float)]
                    )


def lee_compras(ruta: str) -> list[Compra]:
    '''Ejercicio 1'''
    result = []
    with open(ruta, encoding="UTF-8") as f:
        lector = reader(f)
        next(lector)
        for (dni, supermercado, provincia, fecha_llegada, fecha_salida, 
            total_compra) in lector:
            dni = dni.strip()
            supermercado = supermercado.strip()
            provincia = provincia.strip()
            fecha_llegada = parsea_fecha_hora(fecha_llegada.strip())
            fecha_salida = parsea_fecha_hora(fecha_salida.strip())
            total_compra = float(total_compra)
            compra = Compra(dni, supermercado, provincia, fecha_llegada, 
                            fecha_salida, total_compra)
            result.append(compra)
    return result





'''
def compra_maxima_minima_provincia(compras: list[Compra], provincia: str|None) -> tuple[float, float]:
    importes = [c.total_compra for c in compras if provincia is None or c.provincia == provincia]
    return max(importes), min(importes)
'''


def compra_maxima_minima_provincia(compras: list[Compra], provincia:str)->tuple[float, float]:
    filtrado = [compra for compra in compras 
                if provincia is None or compra.provincia == provincia]
    transformado = [compra.total_compra for compra in filtrado]
    max, min = None, None
    for valor in transformado:
        if max is None or max<valor:
            max = valor
        if min is None or min>valor:
            min = valor
    return max, min


def hora_menos_afluencia_2(compras: list[Compra]) -> tuple[int, int]:
    horas = [compra.fecha_llegada.hour for compra in compras]
    contador = Counter(horas)
    return contador.most_common()[-1] 


def hora_menos_afluencia(compras: list[Compra]) -> tuple[int, int]:
    '''Ejercicio 3'''
    agregador = defaultdict(list)
    for c in compras:
        clave = c.fecha_llegada.hour
        agregador[clave].append(c)

    transformador = dict()
    for hora, lista_compras in agregador.items():
        transformador[hora] = len(lista_compras)
    
    return min(transformador.items(), key=lambda par: par[1])

def calcula_facturacion(lista_compras: list[Compra]):
    ''''result = 0
    for compra in lista_compras:
        result += compra.total_compra
    return result'''
    return sum([compra.total_compra for compra in lista_compras])

def supermercados_mas_facturacion(compras: list[Compra], n: int = 3) -> list[tuple[int, tuple[str, float]]]:
    '''Ejercicio 4'''
    agregador = defaultdict(list)
    for compra in compras:
        clave = compra.supermercado
        agregador[clave].append(compra)
    transformador = dict()
    for supermercado, lista_compras in agregador.items():
        transformador[supermercado] = calcula_facturacion(lista_compras)
    ordenados = sorted(transformador.items(), key = lambda par: par[1], reverse=True)[:n]
    #return [(i+1, ordenados[i]) for i in range(0, n)]
    return list(enumerate(ordenados, start=1)) #[t for t in enumerate(ordenados, start=1)]


def clientes_itinerantes(compras: list[Compra], n: int) -> list[tuple[str, list[str]]]:
    '''Ejercicio 5'''
    agregador = defaultdict(list)
    for c in compras:
        clave = c.dni #editar
        agregador[clave].append(c)
    transformador = dict()
    for dni, lista_compras in agregador.items():
        transformador[dni] = sorted(set([c.provincia for c in lista_compras]))

    return [t for t in transformador.items() if len(t[1])>n]















def dias_estrella(compras: list[Compra], supermercado: str, provincia: str) -> list[date]:
    '''Ejercicio 6'''
    filtrado = [compra for compra in compras if compra.supermercado == supermercado and compra.provincia == provincia]
    agregador = defaultdict(list)
    for c in filtrado:
        clave = c.fecha_salida.date()
        agregador[clave].append(c)
    transformador = dict()
    for dia, lista_compras in agregador.items():
        transformador[dia] = calcula_facturacion(lista_compras)

    fechas_ordenadas = sorted(transformador.keys())
    candidatos = zip(fechas_ordenadas,fechas_ordenadas[1:],fechas_ordenadas[2:])
    return [candidato for anterior, candidato, posterior in candidatos 
            if transformador[anterior] < transformador[candidato] and
            transformador[candidato] > transformador[posterior]]