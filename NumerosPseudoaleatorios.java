import java.util.Random;

public class NumerosPseudoaleatorios {

    public static void main(String[] args) {

        // Crear el generador de numeros pseudoaleatorios
        Random generador = new Random();

        // Cantidad de numeros por cada rango
        final int CANTIDAD = 100;

        // Encabezado del programa
        System.out.println("==========================================");
        System.out.println(" GENERACION DE NUMEROS PSEUDOALEATORIOS");
        System.out.println(" Lenguaje: Java");
        System.out.println(" Usuario: " + System.getProperty("user.name"));
        System.out.println("==========================================");

        // Encabezados de la tabla
        System.out.printf("%-8s %-10s %-10s %-10s%n",
                "Nro.", "1-10", "1-50", "1-100");

        System.out.println("------------------------------------------");

        // Generar 100 numeros para cada rango
        for (int i = 1; i <= CANTIDAD; i++) {

            int rango10 = generador.nextInt(10) + 1;
            int rango50 = generador.nextInt(50) + 1;
            int rango100 = generador.nextInt(100) + 1;

            // Mostrar los resultados
            System.out.printf("%-8d %-10d %-10d %-10d%n",
                    i, rango10, rango50, rango100);
        }

        // Resumen de los resultados
        System.out.println("==========================================");
        System.out.println("Numeros por rango: " + CANTIDAD);
        System.out.println("Total generados: " + (CANTIDAD * 3));
        System.out.println("Proceso finalizado correctamente.");
        System.out.println("==========================================");
    }
}