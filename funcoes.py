def show_word(x,y):
    nova_lista = []
    for letra in x:
        if letra != y:
            nova_lista.append('_')
        else:
            nova_lista.append(letra)
            continue
    for i in nova_lista:
        print(i, end=' ')
    
        