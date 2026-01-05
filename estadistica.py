import math

def promedio(datos):
    return sum(datos) / len(datos)


def mediana(datos):
    datos_ordenados = sorted(datos)
    n = len(datos_ordenados)

    if n % 2 == 1:
        return datos_ordenados[n // 2]
    else:
        return 0.5 * (datos_ordenados[n // 2 - 1] + datos_ordenados[n // 2])


def varianza(datos):
    m = promedio(datos)
    return sum((x - m) ** 2 for x in datos) / len(datos)


def desviacion_estandar(datos):
    return math.sqrt(varianza(datos))


def covarianza(x, y):
    mx = promedio(x)
    my = promedio(y)

    return sum((xi - mx) * (yi - my) for xi, yi in zip(x, y)) / len(x)


def correlacion(x, y):
    return covarianza(x, y) / (desviacion_estandar(x) * desviacion_estandar(y))


def mad(datos):
    m = mediana(datos)
    return mediana([abs(x - m) for x in datos])
