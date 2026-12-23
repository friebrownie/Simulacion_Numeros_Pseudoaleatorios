# Generación de números pseudoaleatorios

![Java](https://img.shields.io/badge/Java-25-orange)
![C++](https://img.shields.io/badge/C++-17-blue)
![Python](https://img.shields.io/badge/Python-3.14-yellow)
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

## Descripción del proyecto

Este proyecto académico consiste en el desarrollo de tres programas
implementados en Java, C++ y Python para generar números
pseudoaleatorios mediante las bibliotecas estándar de cada lenguaje.

Cada programa genera 100 números enteros pseudoaleatorios para
cada uno de los siguientes intervalos inclusivos:

- Rango de 1 a 10.
- Rango de 1 a 50.
- Rango de 1 a 100.

Adicionalmente, el programa desarrollado en Python exporta los
resultados a un archivo denominado `tabla.csv`, facilitando su
almacenamiento, visualización y análisis posterior.

## Objetivo general

Implementar programas de generación de números pseudoaleatorios
en diferentes lenguajes de programación, aplicando los fundamentos
de las técnicas de simulación y verificando el cumplimiento de
los intervalos establecidos.

## Objetivos específicos

- Implementar la generación pseudoaleatoria en Java, C++ y Python.
- Generar 100 números enteros por cada intervalo solicitado.
- Organizar los resultados mediante una estructura tabular.
- Exportar los resultados de Python a un archivo CSV.
- Verificar la cantidad de registros y los límites establecidos.
- Comparar los mecanismos de generación de cada lenguaje.

## Tecnologías utilizadas

| Tecnología | Aplicación |
|---|---|
| Java | Generación mediante `java.util.Random` |
| C++ | Generación mediante `std::mt19937` |
| Python | Generación mediante `random.randint()` |
| CSV | Almacenamiento de resultados |
| PowerShell | Validación independiente de los datos |
| Visual Studio Code | Entorno de desarrollo |
| Git y GitHub | Control de versiones |

## Métodos de generación

### Java

Se utiliza la clase `java.util.Random`, cuyo generador se basa
en un algoritmo congruencial lineal.

```java
Random generador = new Random();

int numero10 = generador.nextInt(10) + 1;
int numero50 = generador.nextInt(50) + 1;
int numero100 = generador.nextInt(100) + 1;
```

### C++

Se utiliza el algoritmo Mersenne Twister (MT19937), acompañado
de distribuciones uniformes de números enteros.

```cpp
random_device semilla;
mt19937 generador(semilla());

uniform_int_distribution<int> rango10(1, 10);
uniform_int_distribution<int> rango50(1, 50);
uniform_int_distribution<int> rango100(1, 100);
```

### Python

Se utiliza el módulo `random`, cuyo generador predeterminado
implementa el algoritmo Mersenne Twister.

```python
numero10 = random.randint(1, 10)
numero50 = random.randint(1, 50)
numero100 = random.randint(1, 100)
```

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

## Requisitos de ejecución

Para ejecutar los programas se requiere:

- Java JDK.
- Compilador G++ compatible con C++17.
- Python 3.
- Git (opcional).
- Visual Studio Code (opcional).

## Instalación y ejecución

### Clonar el repositorio

```bash
git clone https://github.com/fricson-encarnacion/Simulacion_Numeros_Pseudoaleatorios.git

cd Simulacion_Numeros_Pseudoaleatorios
```

### Ejecutar Java

Compilar:

```powershell
javac NumerosPseudoaleatorios.java
```

Ejecutar:

```powershell
java NumerosPseudoaleatorios
```

### Ejecutar C++

Compilar:

```powershell
g++ -std=c++17 -Wall -Wextra numeros_pseudoaleatorios.cpp -o numeros_pseudoaleatorios.exe
```

Ejecutar en Windows:

```powershell
.\numeros_pseudoaleatorios.exe
```

### Ejecutar Python

```powershell
python numeros_pseudoaleatorios.py
```

El programa generará automáticamente el archivo `tabla.csv`
en la carpeta del proyecto.

## Archivo CSV

El archivo contiene 100 registros de datos, organizados en cuatro
columnas, además de una fila de encabezados.

Ejemplo correspondiente a los resultados obtenidos durante la práctica:

| Nro | Rango 1-10 | Rango 1-50 | Rango 1-100 |
|---:|---:|---:|---:|
| 1 | 10 | 42 | 3 |
| 2 | 1 | 21 | 93 |
| 3 | 2 | 16 | 12 |
| 4 | 10 | 26 | 73 |
| 5 | 3 | 11 | 56 |

Los resultados pueden variar en cada ejecución debido a la
inicialización del generador pseudoaleatorio.

Una nueva ejecución del programa de Python sobrescribe el
archivo `tabla.csv` con los nuevos resultados.

## Resultados obtenidos

| Lenguaje | Rango 1-10 | Rango 1-50 | Rango 1-100 | Total |
|---|---:|---:|---:|---:|
| Java | 100 | 100 | 100 | 300 |
| C++ | 100 | 100 | 100 | 300 |
| Python | 100 | 100 | 100 | 300 |
| **Total** | **300** | **300** | **300** | **900** |

## Validación de resultados

Se realizó una comprobación independiente mediante PowerShell
sobre el archivo CSV generado por Python.

| Indicador | Rango 1-10 | Rango 1-50 | Rango 1-100 |
|---|---:|---:|---:|
| Cantidad de registros | 100 | 100 | 100 |
| Valor mínimo observado | 1 | 1 | 1 |
| Valor máximo observado | 10 | 50 | 100 |
| Valores fuera del intervalo | 0 | 0 | 0 |
| Cumplimiento de intervalos | 100 % | 100 % | 100 % |

Los resultados obtenidos confirmaron el cumplimiento de la
cantidad de registros y los intervalos solicitados.

Esta validación es funcional y no constituye una prueba
estadística de uniformidad o independencia.

## Aplicaciones

La generación de números pseudoaleatorios constituye una
herramienta fundamental en diferentes áreas de la informática:

- Simulación de sistemas.
- Métodos de Monte Carlo.
- Modelado de procesos estocásticos.
- Investigación de operaciones.
- Experimentación computacional.
- Generación de escenarios de prueba.

## Conclusiones

La implementación permitió aplicar los fundamentos de la
generación pseudoaleatoria mediante tres lenguajes de programación.

Se generaron correctamente 900 números pseudoaleatorios entre
los tres programas y se almacenaron 300 resultados en un
archivo CSV mediante Python.

La validación independiente confirmó que los valores almacenados
respetaron los intervalos establecidos durante la práctica.

## Referencias

- Fernández Casal, R. y colaboradores.
  [Técnicas de Simulación y Remuestreo](https://rubenfcasal.github.io/simbook/).

- Python Software Foundation.
  [Generación de números pseudoaleatorios](https://docs.python.org/es/3/library/random.html).

- Python Software Foundation.
  [Lectura y escritura de archivos CSV](https://docs.python.org/es/3/library/csv.html).

## Autor del repositorio

**Fricson Yahir Encarnación Gómez**

Estudiante de Ingeniería en Sistemas de Información.

Universidad Técnica de Manabí — Ecuador.

[Perfil de GitHub](https://github.com/fricson-encarnacion)

---

Proyecto desarrollado con fines académicos para la asignatura
de Técnicas de Simulación — 2026.