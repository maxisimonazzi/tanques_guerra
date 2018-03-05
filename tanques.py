import random

def imprimir_tabla(cabeceras, filas):

    filas_str = [["" if v is None else str(v) for v in fila] for fila in filas]
    anchos = [len(c) for c in cabeceras]
    for fila in filas_str:
        for i, v in enumerate(fila):
            anchos[i] = max(anchos[i], len(v))

    def linea(sep = "-"):
        return "+" + "+".join(sep * (a + 2) for a in anchos) + "+"

    def formatear(celdas):
        if len(celdas) != len(anchos):
            raise ValueError(
                f"celdas={len(celdas)}, columnas={len(anchos)}"
            )
        return "|" + "|".join(
            f" {celda:<{a}} " for celda, a in zip(celdas, anchos)
        ) + "|"

    print(linea())
    print(formatear(cabeceras))
    print(linea("="))
    for i, fila in enumerate(filas_str):
        print(formatear(fila))
        if i != len(filas_str) - 1:
            print(linea())
    print(linea())


def pedir_entero_positivo(mensaje):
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

def estimar_total(mayor_num_serie, tanques_observados):
    return mayor_num_serie + (mayor_num_serie / tanques_observados) - 1


def main():
    total_tanques_construidos = 16000 
    tanques_vistos = pedir_entero_positivo("¿Cuántos tanques se vieron? ")
    iteraciones = pedir_entero_positivo("¿Cuántas iteraciones querés? ")

    if tanques_vistos > total_tanques_construidos:
        print(f"No se pueden ver más tanques de los construidos. Vistos: {tanques_vistos}, construidos: {total_tanques_construidos}.")
        return

    filas = []
    ultimo_numeros_serie = None

    estimados = []
    diferencias = []
    diferencias_pct = []

    for i in range(1, iteraciones + 1):
        numeros_serie = random.sample(range(1, total_tanques_construidos + 1), k=tanques_vistos)
        mayor_observado = max(numeros_serie)

        total_estimado = estimar_total(mayor_observado, tanques_vistos)
        diferencia = total_tanques_construidos - total_estimado
        diferencia_pct = (diferencia / total_tanques_construidos) * 100

        estimados.append(total_estimado)
        diferencias.append(diferencia)
        diferencias_pct.append(diferencia_pct)

        filas.append([i,total_tanques_construidos,tanques_vistos,mayor_observado,f"{total_estimado:.2f}",f"{diferencia:.2f}",f"{diferencia_pct:.2f}%",])
        ultimo_numeros_serie = numeros_serie

    print("\n=== Reporte ===")
    if iteraciones == 1 and ultimo_numeros_serie is not None:
        print(f"Números de serie observados: {sorted(ultimo_numeros_serie)}")

    imprimir_tabla(["Iteración","Total real","k (observados)","m (mayor serie)","Estimado (m + m/k - 1)","Dif (real - est)","Dif % (real)",],filas,)

    promedio_estimado = sum(estimados) / len(estimados)
    promedio_error_abs = sum(abs(d) for d in diferencias) / len(diferencias)
    promedio_error_abs_pct = sum(abs(p) for p in diferencias_pct) / len(diferencias_pct)

    print("\n=== Promedios ===")
    print(f"Promedio estimado: {promedio_estimado:.2f}")
    print(f"Promedio error absoluto (|real - est|): {promedio_error_abs:.2f}")
    print(f"Promedio error absoluto % (sobre real): {promedio_error_abs_pct:.2f}%")

if __name__ == "__main__":
    main()
