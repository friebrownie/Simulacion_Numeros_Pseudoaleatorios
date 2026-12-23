import random
import csv
import getpass
from pathlib import Path

# Cantidad de numeros por cada rango
CANTIDAD = 100

# Obtener el nombre de usuario del sistema
usuario = getpass.getuser()

# Lista para almacenar los resultados generados
resultados = []

# Encabezado del programa
print("=" * 50)
print(" GENERACION DE NUMEROS PSEUDOALEATORIOS")
print(" Lenguaje: Python")
print(f" Usuario: {usuario}")
print("=" * 50)

# Encabezados de la tabla
print(f"{'Nro.':<8}{'1-10':<10}{'1-50':<10}{'1-100':<10}")
print("-" * 50)

# Generar 100 numeros para cada rango
for i in range(1, CANTIDAD + 1):

    numero10 = random.randint(1, 10)
    numero50 = random.randint(1, 50)
    numero100 = random.randint(1, 100)

    # Almacenar los resultados en la lista
    resultados.append([i, numero10, numero50, numero100])

    # Mostrar los resultados en la terminal
    print(f"{i:<8}{numero10:<10}{numero50:<10}{numero100:<10}")

# Establecer la ubicacion del archivo CSV
ruta_csv = Path(__file__).resolve().parent / "tabla.csv"

# Guardar los resultados en el archivo CSV
with open(ruta_csv, "w", newline="", encoding="utf-8-sig") as archivo:

    escritor = csv.writer(archivo)

    # Escribir los encabezados
    escritor.writerow(["Nro", "Rango_1_10", "Rango_1_50", "Rango_1_100"])

    # Escribir los 100 registros generados
    escritor.writerows(resultados)

# Validar la cantidad de registros y los intervalos
validacion = len(resultados) == CANTIDAD and all(
    1 <= fila[1] <= 10 and
    1 <= fila[2] <= 50 and
    1 <= fila[3] <= 100
    for fila in resultados
)

# Mostrar el resumen final
print("=" * 50)
print(f"Numeros por rango: {CANTIDAD}")
print(f"Total generados: {len(resultados) * 3}")
print(f"Validacion de rangos: {'CORRECTA' if validacion else 'ERROR'}")
print(f"Archivo generado: {ruta_csv.name}")
print("Proceso finalizado correctamente.")
print("=" * 50)