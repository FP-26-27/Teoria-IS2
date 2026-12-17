from collections import defaultdict
from typing import Counter, NamedTuple
from datetime import date, datetime
from csv import reader

LineaTicket = NamedTuple('LineaTicket',
                         [('producto', str),
                          ('unidades', int),
                          ('precio_unidad', float)]
                         )

Ticket = NamedTuple('Ticket',
                    [('cliente', str),
                     ('supermercado', str),
                     ('provincia', str),
                     ('fecha_hora', datetime),
                     ('lineas', list[LineaTicket])]
                    )

def parsea_linea(linea_str: str)-> LineaTicket:
    trozos = linea_str.split(':')
    producto = trozos[0].strip()
    unidades = int(trozos[1].strip())
    precio_unidad = float(trozos[2].strip())
    return LineaTicket(producto, unidades, precio_unidad)

def parsea_lineas(lista_lineas:str)->list[LineaTicket]:
    '''Pechuga de pollo:2:5.14|Galletas:1:1.63|Pan de molde:1:1.57'''
    result = []
    lineas = lista_lineas.split('|')
    for linea in lineas:
        result.append(parsea_linea(linea))
    return result

def lee_tickets(ruta: str)->list[Ticket]:
    result = []
    with open(ruta) as f:
        lector = reader(f)
        next(lector)
        for cliente,supermercado,provincia,fecha_hora,lineas in lector:
            cliente = cliente.strip()
            supermercado = supermercado.strip()
            provincia = provincia.strip()
            fecha_hora = datetime.strptime(fecha_hora.strip(), '%d/%m/%Y %H:%M') #Completar parseo
            lineas = parsea_lineas(lineas.strip()) #Completar parseo
            result.append(Ticket(cliente,supermercado,provincia,fecha_hora,lineas))
    return result

def concatena_lineas_tickets(lista_tickets: list[Ticket])->list[LineaTicket]:
    result = []
    for ticket in lista_tickets:
        result += ticket.lineas
    return result

def unidades_vendidas(lista_tickets: list[Ticket], producto:str, supermercado:str=None)->int:
    tickets_filtrados = [ticket for ticket in lista_tickets if supermercado is None or ticket.supermercado == supermercado]
    lineas_tickets = concatena_lineas_tickets(tickets_filtrados)
    lineas_filtradas = [linea for linea in lineas_tickets if linea.producto == producto]
    unidades_vendidas = [linea.unidades for linea in lineas_filtradas]
    return sum(unidades_vendidas)

def extrae_importe(t: Ticket)->float:
    result = [linea.unidades * linea.precio_unidad for linea in t.lineas]
    return sum(result)

'''ticket_mayor_importe (1,50 puntos): recibe una lista de tuplas de tipo Ticket, 
un supermercado y una provincia. 
Devuelve una tupla (cliente, fecha, importe) con el código del cliente, 
la fecha (de tipo date) y el importe total del ticket de mayor importe de ese 
supermercado en esa provincia. Puede suponer que siempre hay algún 
ticket que cumple las condiciones.'''
def ticket_mayor_importe(lista_tickets: list[Ticket], 
                         supermercado:str, provincia:str)->tuple[str, date, float]:
    filtro_tickets = [ticket for ticket in lista_tickets 
                      if ticket.supermercado == supermercado 
                      and ticket.provincia == provincia]
    result = max(filtro_tickets, key = lambda t: extrae_importe(t))
    return result.cliente, result.fecha_hora.date(), extrae_importe(result)


'''productos_mas_frecuentes (1,25 puntos): recibe una lista de tuplas de tipo 
Ticket y un número entero n, con valor por defecto 3. 
Devuelve una lista de tuplas (producto, número_tickets) con los n productos 
que aparecen en más tickets, en orden decreciente del número de tickets. 
Tenga en cuenta que se pide el número de tickets en los que aparece el producto,
 no el número de unidades vendidas. Se recomienda usar Counter.'''
def productos_mas_frecuentes(lista_tickets: list[Ticket], n:int)->list[tuple[str, int]]:
    lista_lineas = concatena_lineas_tickets(lista_tickets)
    productos = [linea.producto for linea in lista_lineas]
    contador = Counter(productos)
    return contador.most_common(n)


'''productos_estrella_por_supermercado (2,00 puntos): recibe una lista de 
tuplas de tipo Ticket y un número entero n, con valor por defecto 3. 
Devuelve un diccionario que asocia a cada supermercado una lista de tuplas (
producto, facturación) con los n productos que más facturan en ese supermercado,
 en orden decreciente de facturación. 
 La facturación de un producto es la suma de lo que se ha pagado 
 por él en todos los tickets del supermercado, teniendo en cuenta las unidades compradas 
 y el precio por unidad de cada línea.

Se recomienda definir una función auxiliar que reciba una lista de tickets 
y el entero n, y devuelva la lista con los n productos que más facturan en esos tickets.'''

def genera_top_n_productos(lista_tickets: list[Ticket], 
                                           n:int)->list[tuple[str, float]]:
    lista_lineas = concatena_lineas_tickets(lista_tickets)
    agregador = defaultdict(list)
    for linea in lista_lineas:
        clave = linea.producto
        agregador[clave].append(linea)
    transformador = dict()
    for producto, lista_lineas_p in agregador.items():
        transformador[producto] = sum(
            [linea.unidades * linea.precio_unidad for linea in lista_lineas_p])
    return sorted(transformador.items(), key = lambda i: i[1], reverse=True)[:n]
    
def productos_estrella_por_supermercado(lista_tickets: list[Ticket], 
                                        n:int = 3)->dict[str,list[tuple[str,float]]]:
    agregador = defaultdict(list)
    for ticket in lista_tickets:
        clave = ticket.supermercado
        agregador[clave].append(ticket)
    transformador = dict()
    for supermercado, lista_tickets_sup in agregador.items():
        transformador[supermercado] = genera_top_n_productos(lista_tickets_sup, n)
    return transformador

def auxiliar(lista:list[tuple[date, float]], n:int):
    result  = [(tupla_2[0], tupla_2[1]-tupla_1[1]) for tupla_1, tupla_2 in zip(lista, lista[1:])] #((fecha_1, facturacion_1), (fecha_2, facturacion_2))
    return sorted(result, key = lambda i: i[1], reverse=True)[:n]

def genera_top_n_fechas_incremento(lista_tickets: list[Ticket], 
                                           n:int)->list[tuple[date, float]]:
    agregador = defaultdict(list)
    for ticket in lista_tickets:
        clave = ticket.fecha_hora.date()
        agregador[clave].append(ticket)
    transformador = dict()
    for fecha, lista_tickets_fecha in agregador.items():
        transformador[fecha] = sum([extrae_importe(ticket) for ticket in lista_tickets_fecha])
    return auxiliar(sorted(transformador.items()), n)

def mayores_subidas_por_provincia(lista_tickets: list[Ticket], 
                                        n:int = 3)->dict[str,list[tuple[date,float]]]:
    agregador = defaultdict(list)
    for ticket in lista_tickets:
        clave = ticket.provincia
        agregador[clave].append(ticket)
    transformador = dict()
    for provincia, lista_tickets_prov in agregador.items():
        transformador[provincia] = genera_top_n_fechas_incremento(lista_tickets_prov, n)
    return transformador