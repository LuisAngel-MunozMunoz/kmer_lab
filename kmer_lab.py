# Generar k-mers a partir de una secuencia de DNA

# 1. Leer la secuencia de DNA
seq = input("DNA: ").upper()

# Si esta vacia

if not seq:
    print ("Error, la secuencia esta vacia")
    exit(1)

# Ver que solo haya ATCG
for nucleotido in seq:
    if nucleotido not in "ATCG" :
        print(f"El caracter {nucleotido} no es valido")
        exit(1)

# Si la secuencia tiene espacios
seq = seq.replace(" ","")

# 2. Leer el valor de k
k = int(input("valor de k (int): "))

# crear una lista para los gc
kmerconcg = []

# 3. Recorrer la secuencia con una ventana de tamaño k
for i in range(len(seq) - k + 1):

    # mostrar la secuencia 
    print(seq)

    #Linea donde muestra la ubicacion del kmer

    print(" " * i + "^" * k)
    # 4. Extraer el k-mer de la posición actual
    kmer = seq[i:i+k]

    #Para meterle cada kmer al la lista de los gc
    kmerconcg.append(kmer)

    # 5. Mostrar el k-mer
    print(f"Posicion {i} --> {kmer}")

    # Nueva variable para el maximo
    best_gc = 0

    # recorrer la lista para contar cada GC y encontrar el mejor
    for t in kmerconcg:
        cuenta_de_gc =(t.count("G")+(t.count("C")))

        if cuenta_de_gc > best_gc:
            best_gc = cuenta_de_gc
    
    print ("Kmers con mejor contenido de GC")

    # SE MUESTRAN LOS kmers

    for t, l  in enumerate(kmerconcg):
        if (l.count("G")+l.count("C")) == best_gc:
            print (f"Posicion {t} ----> {l}")