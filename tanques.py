"""Problema del tanque de guerra alemán.

El objetivo es estimar la cantidad total de tanques producidos observando
una muestra de números de serie.

Fórmula usada (según consigna):
    Total_estimado = m + (m / k) - 1
Donde:
    m = mayor número de serie observado
    k = cantidad de tanques observados
"""

import random
from typing import Any, List, Optional, Tuple


def imprimir_tabla(cabeceras: List[str], filas: List[List[Any]]) -> None:
    """Imprime una tabla ASCII en consola.

    - `cabeceras` define los títulos de cada columna.
    - `filas` contiene los datos: cada elemento es una fila y debe tener la misma
      cantidad de columnas que `cabeceras`.
    """
    filas_str = [["" if v is None else str(v) for v in fila] for fila in filas]

    anchos = [len(c) for c in cabeceras]
    for fila in filas_str:
        for i, v in enumerate(fila):
            anchos[i] = max(anchos[i], len(v))

    def linea(sep: str = "-") -> str:
        return "+" + "+".join(sep * (a + 2) for a in anchos) + "+"

    def formatear(celdas: List[str]) -> str:
        if len(celdas) != len(anchos):
            raise ValueError(
                "Cantidad de celdas distinta a cantidad de columnas: "
                "celdas={}, columnas={}".format(len(celdas), len(anchos))
            )
        return "|" + "|".join(" {:{}} ".format(celda, a) for celda, a in zip(celdas, anchos)) + "|"

    print(linea("-"))
    print(formatear(cabeceras))
    print(linea("="))
    for i, fila in enumerate(filas_str):
        print(formatear(fila))
        if i != len(filas_str) - 1:
            print(linea("-"))
    print(linea("-"))


def pedir_entero_positivo(mensaje: str) -> int:
    """Pide al usuario un entero positivo por consola y valida."""
    while True:
        entrada = input(mensaje).strip()
        try:
            valor = int(entrada)
        except ValueError:
            print("Entrada inválida. Ingresá un número entero.")
            continue

        if valor <= 0:
            print("El número debe ser mayor que 0.")
            continue

        return valor


def estimar_total(mayor_num_serie: int, tanques_observados: int) -> float:
    """Estimado = m + (m / k) - 1"""
    return mayor_num_serie + (mayor_num_serie / tanques_observados) - 1.0


def _fmt2(x: float) -> str:
    """Formatea un float con 2 decimales."""
    return "{:.2f}".format(x)


def _fmt_pct(x: float) -> str:
    """Formatea un float como porcentaje con 2 decimales."""
    return "{:.2f}%".format(x)


def simular_iteracion(total_real: int, k: int) -> Tuple[List[int], int, float, float, float]:
    """Corre una iteración del experimento.

    Returns:
        (numeros_serie, m, estimado, dif, dif_pct)
    """
    numeros_serie = random.sample(range(1, total_real + 1), k=k)
    m = max(numeros_serie)

    estimado = estimar_total(m, k)
    dif = total_real - estimado
    dif_pct = (dif / total_real) * 100.0
    return numeros_serie, m, estimado, dif, dif_pct


def calcular_promedios(estimados: List[float], difs: List[float], difs_pct: List[float]) -> Tuple[float, float, float]:
    """Calcula promedios de listas de valores."""
    promedio_estimado = sum(estimados) / float(len(estimados))
    promedio_error_abs = sum(abs(d) for d in difs) / float(len(difs))
    promedio_error_abs_pct = sum(abs(p) for p in difs_pct) / float(len(difs_pct))
    return promedio_estimado, promedio_error_abs, promedio_error_abs_pct


def ejecutar_simulacion(total_real: int, k: int, iteraciones: int) -> Tuple[List[List[Any]], Optional[List[int]], Tuple[float, float, float]]:
    """Ejecuta N iteraciones y arma filas + promedios."""
    filas: List[List[Any]] = []
    ultimo_numeros_serie: Optional[List[int]] = None

    estimados: List[float] = []
    difs: List[float] = []
    difs_pct: List[float] = []

    for i in range(1, iteraciones + 1):
        numeros_serie, m, estimado, dif, dif_pct = simular_iteracion(total_real, k)

        estimados.append(estimado)
        difs.append(dif)
        difs_pct.append(dif_pct)

        filas.append(
            [
                i,
                total_real,
                k,
                m,
                _fmt2(estimado),
                _fmt2(dif),
                _fmt_pct(dif_pct),
            ]
        )
        ultimo_numeros_serie = numeros_serie

    promedios = calcular_promedios(estimados, difs, difs_pct)
    return filas, ultimo_numeros_serie, promedios


def main() -> None:
    total_tanques_construidos = 16000  # cargar a mano

    k = pedir_entero_positivo("¿Cuántos tanques se vieron? ")
    iteraciones = pedir_entero_positivo("¿Cuántas iteraciones querés? ")

    if k > total_tanques_construidos:
        print(
            "No se pueden ver más tanques de los construidos. "
            "Vistos: {}, construidos: {}.".format(k, total_tanques_construidos)
        )
        return

    filas, ultima_muestra, (prom_est, prom_err_abs, prom_err_abs_pct) = ejecutar_simulacion(
        total_tanques_construidos, k, iteraciones
    )

    print("\n=== Reporte ===")
    if iteraciones == 1 and ultima_muestra is not None:
        print("Números de serie observados: {}".format(sorted(ultima_muestra)))

    imprimir_tabla(
        [
            "Iteración",
            "Total real",
            "k (observados)",
            "m (mayor serie)",
            "Estimado (m + m/k - 1)",
            "Dif (real - est)",
            "Dif % (real)",
        ],
        filas,
    )

    print("\n=== Promedios ===")
    print("Promedio estimado: {}".format(_fmt2(prom_est)))
    print("Promedio error absoluto (|real - est|): {}".format(_fmt2(prom_err_abs)))
    print("Promedio error absoluto % (sobre real): {}".format(_fmt_pct(prom_err_abs_pct)))


if __name__ == "__main__":
    main()
