# Descripcion del proyecto

### 1. Problema 

Descripción breve del problema que se quiere resolver.

Ejemplo:

    Generar todos los fragmentos consecutivos de longitud k (k-mers) a partir de una secuencia de DNA proporcionada por el usuario.

### 2. Datos de entrada

Especificar qué información recibe el programa.

    una secuencia de DNA introducida por el usuario
    un número entero k que representa el tamaño del k-mer

### 3. Requisitos funcionales

Los requisitos funcionales describen qué debe hacer el programa.

Ejemplo para esta primera versión:

    leer una secuencia de DNA
    leer el valor de k
    recorrer la secuencia
    generar todos los k-mers de longitud k
    mostrar cada k-mer en pantalla


### 4. Requisitos no funcionales

Los requisitos no funcionales describen cómo debe comportarse el programa o restricciones que debe cumplir.

Ejemplos:

    el programa debe aceptar secuencias en mayúsculas o minúsculas
    la secuencia debe convertirse a mayúsculas
    el código debe ser legible y seguir convenciones básicas de estilo

### 5. Algoritmo

Describir en lenguaje simple los pasos de la solución.

Ejemplo:

    Leer la secuencia de DNA.
    Leer el valor de k.
    Recorrer la secuencia desde la posición 0 hasta len(seq) - k.
    En cada posición, extraer un fragmento de longitud k.
    Mostrar el k-mer generado.
