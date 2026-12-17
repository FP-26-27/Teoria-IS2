## Fundamentos de Programación
# Examen de Python: Tickets de supermercado

## Estructura de las carpetas del proyecto

* **/src**: Contiene los diferentes módulos de Python que conforman el proyecto.
    * **tickets.py**: Contiene funciones para explotar los datos de los tickets.
    * **tickets_test.py**: Contiene funciones de test para probar las funciones del módulo `tickets.py`. En este módulo está el main.
    * **parsers.py**: Contiene funciones de conversión de tipos.
* **/data**: Contiene el dataset o datasets del proyecto
    * **tickets.csv**: Archivo con los datos de los tickets.

## Datos disponibles

Se quieren analizar los tickets de compra emitidos durante el año 2025 por varias marcas de supermercados de Andalucía. Para ello se dispone de un archivo en formato CSV codificado en UTF-8. En cada línea del archivo se recoge la siguiente información: el código del cliente (de tipo string); el nombre de la marca del supermercado (de tipo string); el nombre de la provincia (de tipo string); la fecha y hora de la compra (de tipo datetime); y las líneas del ticket, es decir, los productos que se han comprado (de tipo lista de `LineaTicket`). Las primeras líneas son las que se muestran a continuación:

```
cliente,supermercado,provincia,fecha_hora,lineas
C8014,Girasol,Jaén,02/01/2025 11:57,Pechuga de pollo:2:5.14|Galletas:1:1.63|Pan de molde:1:1.57
C3908,Marisma,Cádiz,02/01/2025 12:41,Leche:1:0.90|Pan de molde:2:1.61
C6120,Girasol,Sevilla,02/01/2025 17:41,Agua mineral:2:0.53|Huevos:2:2.13|Atún en lata:2:2.66|Garbanzos:2:1.08|Galletas:2:1.63
```

Las líneas de un ticket están separadas por el carácter `|`. Cada una de ellas contiene tres datos separados por el carácter `:`, que son el nombre del producto, el número de unidades compradas y el precio en euros de cada unidad.

Por ejemplo, la segunda línea del archivo indica que el cliente **C8014** compró en el supermercado **Girasol** de la provincia de **Jaén** el **02/01/2025** a las **11:57**. Su ticket tiene tres líneas: **2** unidades de **Pechuga de pollo** a **5.14** euros cada una, **1** unidad de **Galletas** a **1.63** euros y **1** unidad de **Pan de molde** a **1.57** euros. El importe total del ticket es, por tanto, 2 * 5.14 + 1 * 1.63 + 1 * 1.57 = 13.48 euros.

Tenga en cuenta que:

* Todos los tickets tienen al menos una línea, y un mismo producto no aparece en más de una línea del mismo ticket.
* El precio de un producto puede variar de un supermercado a otro y a lo largo del año.

## Ejercicios a realizar

El objetivo del ejercicio es leer estos datos, realizar distintas operaciones con ellos e implementar los test que permitan probarlas. Cada operación se implementará en una función distinta. Se pide implementar las siguientes funciones y sus test correspondientes usando las `NamedTuple` **LineaTicket** y **Ticket** que se definen a continuación. Tenga en cuenta que se pueden definir funciones auxiliares cuando se considere necesario y que tiene que usar typing para definir las cabeceras de las funciones que implemente:

```python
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
```

La puntuación de cada ejercicio incluye la de su función de test en el módulo `tickets_test.py`, que debe producir la salida por consola que se muestra en los resultados esperados. Las funciones no deben redondear los importes: los dos decimales se consiguen al mostrarlos en el test. El orden de las claves de los diccionarios no es relevante.

1.	**lee_tickets** (2,00 puntos): recibe el nombre de un fichero y devuelve una lista de tuplas de tipo `Ticket` conteniendo todos los datos almacenados en el fichero. Se recomienda definir dos funciones auxiliares: **parsea_linea**, que recibe una cadena con una línea de un ticket (por ejemplo, `'Galletas:1:1.63'`) y devuelve la tupla de tipo `LineaTicket` correspondiente; y **parsea_lineas**, que recibe la cadena con todas las líneas de un ticket y devuelve una lista de tuplas de tipo `LineaTicket`.

_Resultados esperados_:
```python
Número de registros leídos: 1500
Dos primeros registros: [Ticket(cliente='C8014', supermercado='Girasol', provincia='Jaén', fecha_hora=datetime.datetime(2025, 1, 2, 11, 57), lineas=[LineaTicket(producto='Pechuga de pollo', unidades=2, precio_unidad=5.14), LineaTicket(producto='Galletas', unidades=1, precio_unidad=1.63), LineaTicket(producto='Pan de molde', unidades=1, precio_unidad=1.57)]), Ticket(cliente='C3908', supermercado='Marisma', provincia='Cádiz', fecha_hora=datetime.datetime(2025, 1, 2, 12, 41), lineas=[LineaTicket(producto='Leche', unidades=1, precio_unidad=0.9), LineaTicket(producto='Pan de molde', unidades=2, precio_unidad=1.61)])]
Dos últimos registros: [Ticket(cliente='C6035', supermercado='Olivar', provincia='Granada', fecha_hora=datetime.datetime(2025, 12, 29, 18, 16), lineas=[LineaTicket(producto='Huevos', unidades=1, precio_unidad=2.83), LineaTicket(producto='Queso curado', unidades=3, precio_unidad=6.18)]), Ticket(cliente='C8148', supermercado='Marisma', provincia='Sevilla', fecha_hora=datetime.datetime(2025, 12, 30, 10, 32), lineas=[LineaTicket(producto='Leche', unidades=1, precio_unidad=0.93), LineaTicket(producto='Arroz', unidades=3, precio_unidad=1.27), LineaTicket(producto='Yogur natural', unidades=2, precio_unidad=1.53), LineaTicket(producto='Agua mineral', unidades=3, precio_unidad=0.62)])]
```

2.	**unidades_vendidas** (1,00 punto): recibe una lista de tuplas de tipo `Ticket`, el nombre de un producto y un supermercado, con valor por defecto `None`. Devuelve el número total de unidades de ese producto que se han vendido en el supermercado dado como parámetro. Si el supermercado toma el valor `None`, se cuentan las unidades vendidas en todos los supermercados.

_Resultados esperados_:
```python
Unidades vendidas de Aceite de oliva en el supermercado Girasol: 65
Unidades vendidas de Aceite de oliva en el supermercado None: 384
```

3.	**ticket_mayor_importe** (1,50 puntos): recibe una lista de tuplas de tipo `Ticket`, un supermercado y una provincia. Devuelve una tupla (cliente, fecha, importe) con el código del cliente, la fecha (de tipo date) y el importe total del ticket de mayor importe de ese supermercado en esa provincia. Puede suponer que siempre hay algún ticket que cumple las condiciones.

_Resultados esperados_:
```python
El ticket de mayor importe de Alameda en Sevilla es del cliente C8976, del día 22/08/2025, con 46.35 €
```

4.	**productos_mas_frecuentes** (1,25 puntos): recibe una lista de tuplas de tipo `Ticket` y un número entero n, con valor por defecto 3. Devuelve una lista de tuplas (producto, número_tickets) con los n productos que aparecen en más tickets, en orden decreciente del número de tickets. Tenga en cuenta que se pide el número de tickets en los que aparece el producto, no el número de unidades vendidas. Se recomienda usar `Counter`.

_Resultados esperados_:
```python
Los 4 productos que aparecen en más tickets son: [('Leche', 586), ('Huevos', 433), ('Pan de molde', 424), ('Agua mineral', 384)]
```

5.	**productos_estrella_por_supermercado** (2,00 puntos): recibe una lista de tuplas de tipo `Ticket` y un número entero n, con valor por defecto 3. Devuelve un diccionario que asocia a cada supermercado una lista de tuplas (producto, facturación) con los n productos que más facturan en ese supermercado, en orden decreciente de facturación. La facturación de un producto es la suma de lo que se ha pagado por él en todos los tickets del supermercado, teniendo en cuenta las unidades compradas y el precio por unidad de cada línea.

    Se recomienda definir una función auxiliar que reciba una lista de tickets y el entero n, y devuelva la lista con los n productos que más facturan en esos tickets.

_Resultados esperados_:
```python
Los 3 productos con mayor facturación de cada supermercado son:
Girasol: [('Pechuga de pollo', '539.82 €'), ('Aceite de oliva', '455.63 €'), ('Huevos', '393.37 €')]
Marisma: [('Aceite de oliva', '464.18 €'), ('Huevos', '365.73 €'), ('Atún en lata', '300.54 €')]
Alameda: [('Aceite de oliva', '774.76 €'), ('Pechuga de pollo', '710.31 €'), ('Huevos', '468.88 €')]
Olivar: [('Aceite de oliva', '392.59 €'), ('Pechuga de pollo', '296.86 €'), ('Huevos', '265.54 €')]
Trébol: [('Aceite de oliva', '607.14 €'), ('Huevos', '414.33 €'), ('Pechuga de pollo', '401.72 €')]
Levante: [('Aceite de oliva', '504.02 €'), ('Salmón', '356.30 €'), ('Detergente', '270.78 €')]
```

6.	**mayores_subidas_por_provincia** (2,25 puntos): recibe una lista de tuplas de tipo `Ticket` y un número entero n, con valor por defecto 3. Devuelve un diccionario que asocia a cada provincia una lista de tuplas (fecha, subida) con las n mayores subidas de facturación diaria de esa provincia, en orden decreciente de subida. La facturación de un día es la suma de los importes de todos los tickets de ese día en la provincia. Hay una subida cuando un día se factura más que el día anterior; su valor es la diferencia entre ambas facturaciones y su fecha es la del día en el que se factura más. Si una provincia tiene menos de n subidas, se devuelven todas las que haya.

    Solo se tienen en cuenta los días en los que hay algún ticket en la provincia: el "día anterior" es el último día previo con algún ticket, aunque no sea el día inmediatamente anterior en el calendario.

    Se recomienda definir una función auxiliar que reciba una lista de tickets y devuelva un diccionario con la facturación de cada día.

_Resultados esperados_:
```python
Las 2 mayores subidas de facturación de cada provincia son:
Jaén: [('14/01/2025', '35.03 €'), ('06/04/2025', '34.44 €')]
Cádiz: [('12/10/2025', '50.04 €'), ('30/09/2025', '41.18 €')]
Sevilla: [('17/04/2025', '79.56 €'), ('17/03/2025', '76.26 €')]
Córdoba: [('23/01/2025', '35.21 €'), ('22/12/2025', '33.95 €')]
Granada: [('03/03/2025', '60.58 €'), ('29/12/2025', '55.76 €')]
Huelva: [('25/10/2025', '53.33 €'), ('11/07/2025', '47.15 €')]
Almería: [('22/04/2025', '62.73 €'), ('28/01/2025', '59.70 €')]
Málaga: [('18/10/2025', '85.91 €'), ('07/10/2025', '82.45 €')]
```
