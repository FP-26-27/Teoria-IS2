from datetime import datetime, date

def parsea_fecha_hora(fecha_hora_str: str) -> datetime:
    return datetime.strptime(fecha_hora_str, "%d/%m/%Y %H:%M")

def formatea_fecha(fecha: date) -> str:
    return f"{fecha.day:02}/{fecha.month:02}/{fecha.year}"
