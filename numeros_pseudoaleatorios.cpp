#include <iostream>
#include <iomanip>
#include <random>
#include <cstdlib>

using namespace std;

int main() {

    // Cantidad de numeros por cada rango
    const int CANTIDAD = 100;

    // Inicializar el generador pseudoaleatorio Mersenne Twister
    random_device semilla;
    mt19937 generador(semilla());

    // Definir los tres rangos de distribucion uniforme
    uniform_int_distribution<int> rango10(1, 10);
    uniform_int_distribution<int> rango50(1, 50);
    uniform_int_distribution<int> rango100(1, 100);

    // Obtener el nombre de usuario de Windows
    const char* usuario = getenv("USERNAME");

    // Encabezado del programa
    cout << "==========================================" << endl;
    cout << " GENERACION DE NUMEROS PSEUDOALEATORIOS" << endl;
    cout << " Lenguaje: C++" << endl;
    cout << " Usuario: "
         << (usuario ? usuario : "No disponible") << endl;
    cout << "==========================================" << endl;

    // Encabezados de la tabla
    cout << left
         << setw(8) << "Nro."
         << setw(10) << "1-10"
         << setw(10) << "1-50"
         << setw(10) << "1-100" << endl;

    cout << "------------------------------------------" << endl;

    // Generar 100 numeros para cada rango
    for (int i = 1; i <= CANTIDAD; i++) {

        int numero10 = rango10(generador);
        int numero50 = rango50(generador);
        int numero100 = rango100(generador);

        // Mostrar los resultados en columnas
        cout << left
             << setw(8) << i
             << setw(10) << numero10
             << setw(10) << numero50
             << setw(10) << numero100 << endl;
    }

    // Resumen de los resultados
    cout << "==========================================" << endl;
    cout << "Numeros por rango: " << CANTIDAD << endl;
    cout << "Total generados: " << CANTIDAD * 3 << endl;
    cout << "Proceso finalizado correctamente." << endl;
    cout << "==========================================" << endl;

    return 0;
}