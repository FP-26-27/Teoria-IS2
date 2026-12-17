from parsers import formatea_fecha
from tickets import *

def test_lee_tickets(tickets: list[Ticket]) -> None:
    print(f"Número de registros leídos: {len(tickets)}")
    print(f"Dos primeros registros: {tickets[:2]}")
    print(f"Dos últimos registros: {tickets[-2:]}")

def test_unidades_vendidas(tickets: list[Ticket], producto: str, supermercado: str|None) -> None:
    print(f"Unidades vendidas de {producto} en el supermercado {supermercado}: {unidades_vendidas(tickets, producto, supermercado)}")

def test_ticket_mayor_importe(tickets: list[Ticket], supermercado: str, provincia: str) -> None:
    cliente, fecha, importe = ticket_mayor_importe(tickets, supermercado, provincia)
    print(f"El ticket de mayor importe de {supermercado} en {provincia} es del cliente {cliente}, del día {formatea_fecha(fecha)}, con {importe:.2f} €")

def test_productos_mas_frecuentes(tickets: list[Ticket], n: int) -> None:
    print(f"Los {n} productos que aparecen en más tickets son: {productos_mas_frecuentes(tickets, n)}")

def test_productos_estrella_por_supermercado(tickets: list[Ticket], n: int) -> None:
    print(f"Los {n} productos con mayor facturación de cada supermercado son:")
    for supermercado, productos in productos_estrella_por_supermercado(tickets, n).items():
        print(f"{supermercado}: {[(producto, f'{importe:.2f} €') for producto, importe in productos]}")

def test_mayores_subidas_por_provincia(tickets: list[Ticket], n: int) -> None:
    print(f"Las {n} mayores subidas de facturación de cada provincia son:")
    for provincia, subidas in mayores_subidas_por_provincia(tickets, n).items():
        print(f"{provincia}: {[(formatea_fecha(dia), f'{subida:.2f} €') for dia, subida in subidas]}")

if __name__ == '__main__':
    TICKETS = lee_tickets('data/tickets.csv')
    #test_lee_tickets(TICKETS)
    #test_unidades_vendidas(TICKETS, 'Aceite de oliva', 'Girasol')
    #test_unidades_vendidas(TICKETS, 'Aceite de oliva', None)
    #test_ticket_mayor_importe(TICKETS, 'Alameda', 'Sevilla')
    #test_productos_mas_frecuentes(TICKETS, 4)
    #test_productos_estrella_por_supermercado(TICKETS, 3)
    test_mayores_subidas_por_provincia(TICKETS, 2)
