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

# 3. Recorrer la secuencia con una ventana de tamaño k
for i in range(len(seq) - k + 1):

    # 4. Extraer el k-mer de la posición actual
    kmer = seq[i:i+k]

    # 5. Mostrar el k-mer
    print(f"Posicion {i} --> {kmer}")