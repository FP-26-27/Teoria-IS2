from luces import *

def test_lee_luces(luces: list[Iluminacion]) -> None:
    print("*********Ejercicio 1*********")
    print("TEST lee_luces")
    print(f"Número de registros leídos: {len(luces)}")
    print(f"Los tres primeros registros son:{luces[:3]}")

def test_potencia_total_de_distrito(luces: list[Iluminacion]) -> None:
    print("*********Ejercicio 2*********")
    fecha = date(2024, 12, 1)
    print(f"TEST potencia_total_de_distrito para distrito 'Bellavista' desde {fecha}")
    print(f"Potencia total: {potencia_total_de_distrito(luces, 'Bellavista', fecha)} W")
    print("TEST potencia_total_de_distrito para distrito 'Triana'")
    print(f"Potencia total: {potencia_total_de_distrito(luces, 'Triana')} W")

def test_distritos_con_todos_los_adornos(luces: list[Iluminacion]) -> None:
    print("*********Ejercicio 3*********")
    adornos = {'Guirnalda', 'Bola_Navideña', 'Estrella_Polar'}
    print(f"TEST distritos_con_todos_los_adornos para adornos: {adornos}")
    print(f"Barrios con todos los adornos: {distritos_con_todos_los_adornos(luces, adornos)}")

def test_distrito_mas_inversion(luces: list[Iluminacion]) -> None:
    print("*********Ejercicio 4*********")
    for tipo in [None, 'Proyeccion']:
        print(f"TEST distrito_mas_inversion para tipo '{tipo}'")
        distrito, inversion = distrito_mas_inversion(luces, tipo)
        print(f"Distrito con más inversión: {distrito} (Inversión: {inversion} €)")

def test_ranking_variedad_normalizado_por_coste(luces: list[Iluminacion]) -> None:
    print("*********Ejercicio 5*********")
    print("TEST ranking_variedad_normalizado_por_coste para tipo 'LED_Dinamico' y n=5")
    print(f"Ranking de calles: {ranking_variedad_normalizado_por_coste(luces, 'LED_Dinamico', 5)}")

def test_coste_medio_diario_por_distrito(luces: list[Iluminacion]) -> None:
    print("*********Ejercicio 6*********")
    for umbral in [100.0, 300.0]:
        print(f"TEST coste_medio_diario_por_distrito para umbral {umbral}")
        for distrito, coste in coste_medio_diario_por_distrito(luces, umbral).items():
            print(f"distrito: {distrito}, Coste medio diario: {coste:.2f} €/día")

if __name__ == '__main__':
    LUCES = lee_luces('data/luces.csv')
    #test_lee_luces(LUCES)
    #test_potencia_total_de_distrito(LUCES)
    #test_distritos_con_todos_los_adornos(LUCES)
    test_distrito_mas_inversion(LUCES)
    #test_ranking_variedad_normalizado_por_coste(LUCES)
    #test_coste_medio_diario_por_distrito(LUCES)
