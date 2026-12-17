from compras import *

def test_lee_compras(compras: list[Compra]) -> None:
    print(f"Número de registros leídos: {len(compras)}")
    print(f"Tres primeros registros: {compras[:3]}")
    print(f"Tres últimos registros: {compras[-3:]}")

def test_compra_maxima_minima_provincia(compras: list[Compra], provincia: str|None) -> None:
    maximo, minimo = compra_maxima_minima_provincia(compras, provincia)
    print(f"Importe máximo de la provincia de {provincia} : {maximo} . Importe mínimo: {minimo}")

def test_hora_menos_afluencia(compras: list[Compra]) -> None:
    hora, llegadas = hora_menos_afluencia(compras)
    print(f"La hora con menos afluencia es: {hora} h. con {llegadas} llegadas de clientes")

def test_supermercados_mas_facturacion(compras: list[Compra], n: int) -> None:
    print(f"Los {n} supermercados con más facturación son: {supermercados_mas_facturacion(compras, n)}")

def test_clientes_itinerantes(compras: list[Compra], n: int) -> None:
    print(f"Los clientes itinerantes que han comprado en más de {n} provincias son: {clientes_itinerantes(compras, n)}")

def test_dias_estrella(compras: list[Compra], supermercado: str, provincia: str) -> None:
    dias = [formatea_fecha(d) for d in dias_estrella(compras, supermercado, provincia)]
    print(f"Los días estrella del supermercado {supermercado} de la provincia de {provincia} son: {dias}")

if __name__ == '__main__':
    COMPRAS = lee_compras('data/compras.csv')
    test_lee_compras(COMPRAS)
    test_compra_maxima_minima_provincia(COMPRAS, 'Huelva')
    test_compra_maxima_minima_provincia(COMPRAS, None)
    test_hora_menos_afluencia(COMPRAS)
    test_supermercados_mas_facturacion(COMPRAS, 2)
    test_clientes_itinerantes(COMPRAS, 7)
    test_dias_estrella(COMPRAS, 'Aldi', 'Huelva')
