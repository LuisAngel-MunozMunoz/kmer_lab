# Descripcion del proyecto

### 1. Problema 

    - Generar todos los fragmentos consecutivos de longitud k (k-mers)  a      partir de una secuencia de DNA proporcionada por el usuario.

### 2. Datos de entrada

    - una secuencia de DNA introducida por el usuario
    - un número entero k que representa el tamaño del k-mer

### 3. Requisitos funcionales


    - leer una secuencia de DNA
    - leer el valor de k
    - recorrer la secuencia
    - generar todos los k-mers de longitud k
    - mostrar cada k-mer en pantalla


### 4. Requisitos no funcionales

    - el programa debe aceptar secuencias en mayúsculas o minúsculas
    - la secuencia debe convertirse a mayúsculas
    - el código debe ser legible y seguir convenciones básicas de estilo

### 5. Algoritmo (Analisis y diseño)

    1. Leer la secuencia de DNA.
    2. Leer el valor de k.
    3. Recorrer la secuencia desde la posición 0 hasta len(seq) - k.
    4. En cada posición, extraer un fragmento de longitud k.
    5. Mostrar el k-mer generado.

## Salida

```txt
Posicion 0 --> ATG
Posicion 1 --> TGC
Posicion 2 --> GCG
```



# Fase 3 / mejor k-mer por contenido de GC

## Problema ampliado

    - Además de generar todos los k-mers, ahora queremos evaluar cada uno para determinar cuál tiene mayor contenido GC.

## Datos de entrada

    - una secuencia de DNA proporcionada por el usuario
    - un valor entero k

## Nuevos requisitos

A los requisitos anteriores se agregan los siguientes:

    - calcular cuántos nucleótidos G o C tiene cada k-mer
    - comparar el valor GC de cada k-mer con el mejor encontrado hasta  el momento
    - guardar el mejor k-mer
    - guardar la posición donde aparece
    - mostrar al final el mejor resultado encontrado

## Salida Esperada:

kmer=ATG GC=1
Best so far → ATG (GC=1)

kmer=TGC GC=2
Best so far → TGC (GC=2)

kmer=GCG GC=3
Best so far → GCG (GC=3)

Final best k-mer: GCG
Position: 2
GC count: 3


# Fase 4

## Problema ampliado

    Además de generar k-mers y encontrar el mejor por contenido GC, ahora queremos visualizar el proceso de recorrido de la secuencia con una ventana deslizante.
## Datos de entrada

    una secuencia de DNA proporcionada por el usuario
    un valor entero k

## Nuevos requisitos

A los requisitos anteriores se agregan los siguientes:

    mostrar la secuencia completa en cada iteración
    mostrar una línea visual que indique la posición actual de la ventana de tamaño k
    alinear esa visualización con el k-mer que se está evaluando
