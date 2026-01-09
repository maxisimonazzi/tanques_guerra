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
from typing import Any, List, Optional

def imprimir_tabla(cabeceras: List[str], filas: List[List[Any]]) -> None:
    """Imprime una tabla ASCII en consola.

    - `cabeceras` define los títulos de cada columna.
    - `filas` contiene los datos: cada elemento es una fila y debe tener la misma
      cantidad de columnas que `cabeceras`.

    La función calcula el ancho máximo por columna (mirando cabecera + todas las
    celdas), arma separadores y luego imprime:
    1) cabeceras
    2) una línea divisoria
    3) todas las filas de datos

    No devuelve nada: su único efecto es imprimir la tabla.
    """

    filas_str = [["" if v is None else str(v) for v in fila] for fila in filas]  # Normaliza cada celda a string para medir/anidar correctamente
    anchos = [len(c) for c in cabeceras]  # Guarda el ancho (caracteres) mínimo inicial por columna (arranca en el largo de la cabecera)
    for fila in filas_str:
        for i, v in enumerate(fila):
            anchos[i] = max(anchos[i], len(v))  # Actualiza el ancho máximo por columna comparando contra el largo de cada celda

    def linea(sep: str = "-") -> str:
        """Construye una línea separadora de la tabla usando el separador `sep`."""
        return "+" + "+".join(sep * (a + 2) for a in anchos) + "+"

    def formatear(celdas: List[str]) -> str:
        """Formatea una lista de celdas (strings) alineándolas según `anchos`."""
        if len(celdas) != len(anchos):
            raise ValueError(
                "Cantidad de celdas distinta a cantidad de columnas: "
                f"celdas={len(celdas)}, columnas={len(anchos)}"
            )
        return "|" + "|".join(
            f" {celda:<{a}} " for celda, a in zip(celdas, anchos)
        ) + "|"

    print(linea("-"))
    print(formatear(cabeceras))
    print(linea("="))
    for i, fila in enumerate(filas_str):
        print(formatear(fila))
        if i != len(filas_str) - 1:
            print(linea("-"))
    print(linea("-"))


def pedir_entero_positivo(mensaje: str) -> int:
    """Pide al usuario un entero positivo por consola.

    - Muestra `mensaje` y lee la entrada.
    - Valida que sea un entero.
    - Valida que sea mayor que 0.

    Repite indefinidamente hasta recibir un valor válido.
    Devuelve el entero validado.
    """
    while True:
        try:
            valor = int(input(mensaje).strip())  # Numero ingresado por el usuario (se recorta para evitar espacios)
        except ValueError:
            print("Entrada inválida. Ingresá un número entero.")
            continue

        if valor <= 0:
            print("El número debe ser mayor que 0.")
            continue

        return valor


def estimar_total(mayor_num_serie: int, tanques_observados: int) -> float:
    """Estima el total de tanques producidos a partir de una muestra.

    Usa la fórmula del problema del "tanque de guerra alemán":

        Estimado = m + (m / k) - 1

    donde:
    - `mayor_num_serie` (m) es el mayor número de serie observado en la muestra
    - `tanques_observados` (k) es el tamaño de la muestra

    Devuelve el estimado como `float` (porque incluye división).
    """
    return mayor_num_serie + (mayor_num_serie / tanques_observados) - 1


def main() -> None:
    """Flujo general:
    1) Define el total real (para poder comparar contra el estimado).
    2) Pregunta cuántos tanques se observaron (`k`) y cuántas iteraciones se harán.
    3) Para cada iteración: genera una muestra aleatoria de números de serie, calcula
       `m`, estima el total y computa diferencias (absoluta y porcentual).
    4) Imprime una tabla con una fila por iteración.
    5) Imprime promedios (estimado promedio y error absoluto promedio).
    """
    # Total real de tanques construidos (cargar a mano)
    total_tanques_construidos = 16000 

    # Alternativa: total real al azar entre 1000 y 5000
    # total_tanques_construidos = random.randint(1000, 5000)

    tanques_vistos = pedir_entero_positivo("¿Cuántos tanques se vieron? ")  # Tamaño de la muestra k: cuántos números de serie se “observan”
    iteraciones = pedir_entero_positivo("¿Cuántas iteraciones querés? ")  # Cantidad de repeticiones del experimento para ver variación de resultados

    if tanques_vistos > total_tanques_construidos:
        print(
            "No se pueden ver más tanques de los construidos. "
            f"Vistos: {tanques_vistos}, construidos: {total_tanques_construidos}."
        )
        return

    filas: List[List[Any]] = []  # Filas que se imprimirán en la tabla (una por iteración)
    ultimo_numeros_serie: Optional[List[int]] = None  # Guarda la última muestra para imprimirla solo si iteraciones == 1

    estimados: List[float] = []  # Guarda cada total estimado para luego calcular el promedio de estimados
    diferencias: List[float] = []  # Guarda cada diferencia (real - estimado) para luego calcular el error absoluto promedio
    diferencias_pct: List[float] = []  # Guarda cada diferencia porcentual para luego calcular el error absoluto porcentual promedio

    for i in range(1, iteraciones + 1):
        # Generar números de serie al azar entre 1 y el total real.
        # Usamos muestreo SIN reemplazo (no tiene sentido ver el mismo tanque dos veces en la muestra).
        numeros_serie = random.sample(  # Muestra aleatoria de k números de serie únicos (sin reemplazo)
            range(1, total_tanques_construidos + 1), k=tanques_vistos
        )
        mayor_observado = max(numeros_serie)  # m: el mayor número de serie observado en la muestra

        total_estimado = estimar_total(mayor_observado, tanques_vistos)  # Estimación del total usando m y k
        diferencia = total_tanques_construidos - total_estimado  # Error con signo: positivo si el estimado quedó por debajo del real
        diferencia_pct = (diferencia / total_tanques_construidos) * 100  # Error porcentual con signo, relativo al total real

        estimados.append(total_estimado)
        diferencias.append(diferencia)
        diferencias_pct.append(diferencia_pct)

        filas.append(
            [
                i,
                total_tanques_construidos,
                tanques_vistos,
                mayor_observado,
                f"{total_estimado:.2f}",
                f"{diferencia:.2f}",
                f"{diferencia_pct:.2f}%",
            ]
        )
        ultimo_numeros_serie = numeros_serie  # Se mantiene para poder mostrar la muestra si solo hubo 1 iteración

    print("\n=== Reporte ===")
    if iteraciones == 1 and ultimo_numeros_serie is not None:
        print(f"Números de serie observados: {sorted(ultimo_numeros_serie)}")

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

    promedio_estimado = sum(estimados) / len(estimados)  # Promedio simple de los estimados (no usa valor absoluto porque no es un “error”)
    promedio_error_abs = sum(abs(d) for d in diferencias) / len(diferencias)  # Promedio del error absoluto (evita cancelación entre + y -)
    promedio_error_abs_pct = sum(abs(p) for p in diferencias_pct) / len(diferencias_pct)  # Promedio del error porcentual absoluto (sobre el real)

    print("\n=== Promedios ===")
    print(f"Promedio estimado: {promedio_estimado:.2f}")
    print(f"Promedio error absoluto (|real - est|): {promedio_error_abs:.2f}")
    print(f"Promedio error absoluto % (sobre real): {promedio_error_abs_pct:.2f}%")


if __name__ == "__main__":
    main()
