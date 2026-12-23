# Generación de números pseudoaleatorios

![Java](https://img.shields.io/badge/Java-25-orange)
![C++](https://img.shields.io/badge/C%2B%2B-17-blue)
![Python](https://img.shields.io/badge/Python-3.14-yellow)
![CSV](https://img.shields.io/badge/Datos-CSV-brightgreen)
![Estado](https://img.shields.io/badge/Estado-Completado-success)
![UTM](https://img.shields.io/badge/Universidad-UTM-green)

## Información académica

| Campo | Información |
|---|---|
| Universidad | Universidad Técnica de Manabí (UTM) |
| Carrera | Ingeniería en Sistemas de Información |
| Asignatura | Técnicas de Simulación |
| Actividad | Generación de números pseudoaleatorios |
| Modalidad | Trabajo grupal |
| Periodo académico | 2026 |

## Integrantes del grupo

| N.º | Apellidos y nombres |
|---:|---|
| 1 | Encarnación Gómez Fricson Yahir |
| 2 | Anchundia Cedeño Mathews Leonardo |
| 3 | Zambrano Loor María Gabriela |
| 4 | Alvarado Junqui Jhonny Boris |

## Descripción del proyecto

Este proyecto académico consiste en el desarrollo de tres programas
implementados en Java, C++ y Python para generar números
pseudoaleatorios mediante las bibliotecas estándar de cada lenguaje
de programación.

Cada programa genera 100 números enteros pseudoaleatorios para
cada uno de los siguientes intervalos inclusivos:

- Rango de 1 a 10.
- Rango de 1 a 50.
- Rango de 1 a 100.

Cada implementación genera un total de 300 números
pseudoaleatorios, obteniendo 900 números entre los tres programas.

Adicionalmente, el programa desarrollado en Python exporta los
resultados a un archivo denominado `tabla.csv`, facilitando su
almacenamiento, visualización, validación y análisis posterior.

## Objetivo general

Implementar programas de generación de números pseudoaleatorios
en Java, C++ y Python, aplicando los fundamentos de las técnicas
de simulación y verificando el cumplimiento de los intervalos
establecidos mediante herramientas computacionales.

## Objetivos específicos

- Implementar mecanismos de generación pseudoaleatoria en tres
  lenguajes de programación.
- Generar 100 números enteros por cada intervalo solicitado.
- Organizar los resultados mediante una estructura tabular.
- Exportar los resultados de Python a un archivo CSV.
- Verificar la cantidad de registros y los límites establecidos.
- Identificar las diferencias entre los mecanismos de generación
  empleados por cada lenguaje.

## Fundamento teórico

Los números pseudoaleatorios son valores generados mediante
algoritmos matemáticos deterministas que buscan reproducir
determinadas propiedades estadísticas de las secuencias aleatorias.

A diferencia de los números aleatorios obtenidos de fenómenos
físicos, los números pseudoaleatorios dependen de un algoritmo
y de un estado inicial, generalmente establecido mediante una
semilla.

Su utilización es fundamental en las técnicas de simulación,
puesto que permite representar fenómenos sujetos a incertidumbre,
experimentar con diferentes escenarios y reproducir resultados
cuando se utiliza una configuración inicial equivalente.

## Tecnologías utilizadas

| Tecnología | Aplicación |
|---|---|
| Java | Generación mediante `java.util.Random` |
| C++ | Generación mediante `std::mt19937` |
| Python | Generación mediante `random.randint()` |
| CSV | Almacenamiento de resultados |
| PowerShell | Validación independiente de los datos |
| Visual Studio Code | Entorno de desarrollo |
| Git | Control de versiones |
| GitHub | Alojamiento del código fuente |

## Entorno de desarrollo

Durante la ejecución de la práctica se verificaron las siguientes
versiones mediante la terminal de PowerShell:

| Herramienta | Versión |
|---|---|
| Java JDK | OpenJDK 25.0.5.1 LTS |
| Compilador Java | javac 25.0.5.1 |
| Compilador C++ | G++ 16.2.0 |
| Estándar de C++ | C++17 |
| Python | 3.14.7 |
| Sistema operativo | Windows |

## Métodos de generación

### 1. Java

Se utiliza la clase `java.util.Random`, cuyo generador se basa
en un algoritmo congruencial lineal.

La función `nextInt(n)` genera números enteros comprendidos
entre 0 y n-1. Para obtener los intervalos solicitados,
se suma una unidad al resultado.

```java
Random generador = new Random();

int numero10 = generador.nextInt(10) + 1;
int numero50 = generador.nextInt(50) + 1;
int numero100 = generador.nextInt(100) + 1;
```

### 2. C++

Se utiliza el algoritmo Mersenne Twister (MT19937), acompañado
de distribuciones uniformes de números enteros.

La clase `uniform_int_distribution<int>` permite establecer
directamente los límites inferior y superior del intervalo.

```cpp
random_device semilla;
mt19937 generador(semilla());

uniform_int_distribution<int> rango10(1, 10);
uniform_int_distribution<int> rango50(1, 50);
uniform_int_distribution<int> rango100(1, 100);
```

### 3. Python

Se utiliza el módulo `random`, cuyo generador predeterminado
implementa el algoritmo Mersenne Twister.

La función `random.randint(a, b)` permite generar números
enteros incluyendo ambos extremos del intervalo.

```python
numero10 = random.randint(1, 10)
numero50 = random.randint(1, 50)
numero100 = random.randint(1, 100)
```

## Comparación de los métodos

| Característica | Java | C++ | Python |
|---|---|---|---|
| Biblioteca | `java.util.Random` | `<random>` | `random` |
| Algoritmo | Congruencial lineal | Mersenne Twister | Mersenne Twister |
| Generación de enteros | `nextInt()` | `uniform_int_distribution` | `randint()` |
| Intervalos inclusivos | Mediante ajuste | Sí | Sí |
| Cantidad generada | 300 | 300 | 300 |
| Exportación a CSV | No implementada | No implementada | Sí |

## Estructura del proyecto

```text
Simulacion_Numeros_Pseudoaleatorios/
│
├── .gitignore
├── README.md
├── NumerosPseudoaleatorios.java
├── numeros_pseudoaleatorios.cpp
├── numeros_pseudoaleatorios.py
└── tabla.csv
```

Los archivos compilados de Java y C++, así como los archivos
temporales de Python, se excluyen del repositorio mediante
el archivo `.gitignore`.

## Requisitos de ejecución

Para ejecutar los programas se requiere:

- Java Development Kit (JDK).
- Compilador G++ compatible con C++17.
- Python 3.
- Git (opcional).
- Visual Studio Code (opcional).

No se requiere instalar bibliotecas externas, puesto que los
programas utilizan las bibliotecas estándar de cada lenguaje.

## Instalación y ejecución

### Clonar el repositorio

```bash
git clone https://github.com/fricson-encarnacion/Simulacion_Numeros_Pseudoaleatorios.git
```

Ingresar a la carpeta del proyecto:

```bash
cd Simulacion_Numeros_Pseudoaleatorios
```

### Ejecutar el programa en Java

Compilar el código fuente:

```powershell
javac NumerosPseudoaleatorios.java
```

Ejecutar el programa:

```powershell
java NumerosPseudoaleatorios
```

### Ejecutar el programa en C++

Compilar el código fuente:

```powershell
g++ -std=c++17 -Wall -Wextra numeros_pseudoaleatorios.cpp -o numeros_pseudoaleatorios.exe
```

Ejecutar el programa en Windows:

```powershell
.\numeros_pseudoaleatorios.exe
```

### Ejecutar el programa en Python

```powershell
python numeros_pseudoaleatorios.py
```

El programa generará automáticamente el archivo `tabla.csv`
en la carpeta del proyecto.

## Archivo CSV

El archivo `tabla.csv` contiene los resultados generados
por el programa desarrollado en Python.

Su estructura está conformada por:

| Elemento | Cantidad |
|---|---:|
| Filas de encabezado | 1 |
| Filas de datos | 100 |
| Total de filas | 101 |
| Columnas | 4 |
| Números pseudoaleatorios | 300 |

### Ejemplo de los resultados obtenidos

Los siguientes valores corresponden a los registros reales
obtenidos durante la ejecución de la práctica:

| Nro | Rango_1_10 | Rango_1_50 | Rango_1_100 |
|---:|---:|---:|---:|
| 1 | 10 | 42 | 3 |
| 2 | 1 | 21 | 93 |
| 3 | 2 | 16 | 12 |
| 4 | 10 | 26 | 73 |
| 5 | 3 | 11 | 56 |
| 6 | 4 | 40 | 48 |
| 7 | 10 | 41 | 73 |
| 8 | 2 | 2 | 12 |
| 9 | 4 | 17 | 5 |
| 10 | 1 | 16 | 14 |

[Consultar archivo CSV completo](./tabla.csv)

Los resultados pueden variar en cada ejecución debido a la
inicialización del generador pseudoaleatorio.

**Nota:** una nueva ejecución del programa de Python sobrescribe
el archivo `tabla.csv` con los resultados generados.

## Resultados obtenidos

| Lenguaje | Rango 1-10 | Rango 1-50 | Rango 1-100 | Total |
|---|---:|---:|---:|---:|
| Java | 100 | 100 | 100 | 300 |
| C++ | 100 | 100 | 100 | 300 |
| Python | 100 | 100 | 100 | 300 |
| **Total** | **300** | **300** | **300** | **900** |

Los tres programas fueron compilados o ejecutados correctamente,
cumpliendo con las cantidades establecidas para cada intervalo.

## Validación de resultados

Se realizó una comprobación independiente mediante PowerShell
sobre el archivo CSV generado por Python, con el propósito
de verificar la cantidad de registros y el cumplimiento de
los intervalos solicitados.

### Resultados de la validación

| Indicador | Rango 1-10 | Rango 1-50 | Rango 1-100 |
|---|---:|---:|---:|
| Cantidad de registros | 100 | 100 | 100 |
| Valor mínimo observado | 1 | 1 | 1 |
| Valor máximo observado | 10 | 50 | 100 |
| Valores fuera del intervalo | 0 | 0 | 0 |
| Cumplimiento de intervalos | 100 % | 100 % | 100 % |
| Estado | Correcto | Correcto | Correcto |

### Código de validación en PowerShell

```powershell
$datos = @(Import-Csv -Path ".\tabla.csv")

Write-Host "Cantidad de registros: $($datos.Count)"
Write-Host "Total de numeros: $($datos.Count * 3)"

foreach ($limite in @(10, 50, 100)) {

    $columna = "Rango_1_$limite"

    $valores = @(
        $datos | ForEach-Object { [int]($_.$columna) }
    )

    $estadisticas = $valores |
        Measure-Object -Minimum -Maximum

    $invalidos = @(
        $valores |
        Where-Object { $_ -lt 1 -or $_ -gt $limite }
    ).Count

    Write-Host ""
    Write-Host "Rango 1-$limite"
    Write-Host "Cantidad: $($valores.Count)"
    Write-Host "Valor minimo: $($estadisticas.Minimum)"
    Write-Host "Valor maximo: $($estadisticas.Maximum)"
    Write-Host "Valores fuera del rango: $invalidos"
}
```

Los resultados obtenidos confirmaron que los 300 números
almacenados en el archivo CSV respetaron los intervalos
establecidos.

Esta validación es de carácter funcional y no constituye
una prueba estadística de uniformidad o independencia.

## Aplicaciones de los números pseudoaleatorios

La generación de números pseudoaleatorios constituye una
herramienta fundamental en diferentes áreas de la informática,
entre las cuales se encuentran:

- Simulación de sistemas.
- Métodos de Monte Carlo.
- Modelado de procesos estocásticos.
- Investigación de operaciones.
- Experimentación computacional.
- Desarrollo de videojuegos.
- Generación de escenarios de prueba.
- Evaluación de algoritmos.

Los generadores utilizados en esta práctica están orientados
a aplicaciones de simulación y no deben utilizarse para generar
contraseñas, claves criptográficas o tokens de seguridad.

## Conclusiones

La implementación de los tres programas permitió aplicar
los fundamentos teóricos de la generación de números
pseudoaleatorios mediante Java, C++ y Python.

Se generaron correctamente 900 números pseudoaleatorios
entre los tres programas, distribuidos en los intervalos
de 1 a 10, 1 a 50 y 1 a 100.

La exportación de los resultados mediante Python permitió
almacenar 300 números pseudoaleatorios en un archivo CSV
con 100 registros de datos, facilitando su análisis posterior.

La validación independiente realizada mediante PowerShell
confirmó que los datos almacenados respetaron los límites
establecidos, sin detectar valores fuera de los intervalos.

Finalmente, la práctica permitió comprender la importancia
de los generadores pseudoaleatorios en la representación
computacional de fenómenos sujetos a incertidumbre y su
aplicación en las técnicas de simulación.

## Referencias bibliográficas

[1] R. Fernández Casal y colaboradores,
*Técnicas de Simulación y Remuestreo*.

Disponible en:
https://rubenfcasal.github.io/simbook/

[2] Python Software Foundation,
*random — Generación de números pseudoaleatorios*.

Disponible en:
https://docs.python.org/es/3/library/random.html

[3] Python Software Foundation,
*csv — Lectura y escritura de archivos CSV*.

Disponible en:
https://docs.python.org/es/3/library/csv.html

## Créditos

Proyecto desarrollado por estudiantes de la carrera de
Ingeniería en Sistemas de Información de la Universidad
Técnica de Manabí (UTM).

**Integrantes:**

- Encarnación Gómez Fricson Yahir.
- Anchundia Cedeño Mathews Leonardo.
- Zambrano Loor María Gabriela.
- Alvarado Junqui Jhonny Boris.

**Propietario y administrador del repositorio:**

[Fricson Yahir Encarnación Gómez](https://github.com/fricson-encarnacion)

**Asignatura:** Técnicas de Simulación.

**Modalidad:** Trabajo académico grupal.

**Periodo académico:** 2026.

---

<div align="center">

**UNIVERSIDAD TÉCNICA DE MANABÍ**

Ingeniería en Sistemas de Información

Técnicas de Simulación — 2026

Proyecto desarrollado con fines académicos.

Portoviejo, Manabí — Ecuador.

</div>