# Generador de K-mers/Fase 2

### Como usarlo
    uv run python kmer_lab.py desde python-ia-2026/kmer_lab

## 1. Descripción del problema 
Descrubir los numeros de kmers en una secuencia dada y mostrar cuales son

## 2. Objetivo del software

Desarrollar un programa en Python que:

- Reciba una secuencia de ADN introducida por el usuario.

- Verifique que la secuencia no esté vacía.

- Compruebe que solo contenga los nucleótidos A, T, C y G.

- Reciba un valor entero k.

- Genere los k-mers correspondientes.

- Muestre cada k-mer junto con la posición donde aparece.

## 3. Requisitos funcionales

El software debe:

- Solicitar al usuario una secuencia de ADN.

- Convertir la secuencia a mayúsculas.

- Verificar que la secuencia no esté vacía.

- Verificar que la secuencia solo contenga caracteres válidos (A, T, C, G).

- Eliminar espacios en blanco dentro de la secuencia.

- Solicitar al usuario el valor de k.

- Generar los k-mers utilizando una ventana deslizante.

- Mostrar cada k-mer con su posición inicial en la secuencia.o 2

## 4. Requisitos no funcionales
- Legibilidad: el código debe ser claro y fácil de entender.

- Reproducibilidad: el programa debe generar siempre los mismos resultados para la misma entrada.

- Portabilidad: el programa debe poder ejecutarse en cualquier sistema con Python instalado.

- Simplicidad: el algoritmo debe ser simple y eficiente.

## 5. Supuestos y limitaciones
### Supuestos

- La secuencia corresponde a ADN.

- Solo se aceptan los nucleótidos A, T, C y G.

- El valor k es un número entero positivo.

### Limitaciones

- El programa no maneja nucleótidos ambiguos como N, R, Y.

- No valida si k es mayor que la longitud de la secuencia.

- El programa trabaja solo con una secuencia a la vez.

## 6. Análisis del problema

El algoritmo sigue las siguientes etapas:

1. Lectura de la secuencia

    El programa solicita al usuario una secuencia de ADN mediante input().

2. Validación de la secuencia

    Se realizan tres validaciones:

    La secuencia no debe estar vacía.

    La secuencia se convierte a mayúsculas.

    Cada carácter debe pertenecer al conjunto ATCG.

3. Limpieza de la secuencia

    Se eliminan espacios en blanco

4. Lectura del valor de k

    El usuario introduce un valor entero k que indica el tamaño del k-mer.

5. Generación de k-mers

    Se recorre la secuencia utilizando un bucle for que simula una ventana deslizante.

6. Extracción del k-mer

    En cada iteración se obtiene una subsecuencia:

7. Salida de resultados

    El programa imprime:

    La posición del k-mer

    El k-mer correspondiente

## 7. Diseño de la solución
El flujo del programa es:

1. Leer secuencia

2. Validar secuencia

3. Limpiar espacios

4. Leer valor de k

5. Generar k-mers

6. Mostrar resultados

## 8. Diagramas (opcional pero recomendado)
Incluir diagramas Mermaid que ayuden a entender el sistema.

