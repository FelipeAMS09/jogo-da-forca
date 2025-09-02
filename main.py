import random


words = ['elefante', 'futebol', 'cachorro', 'motocicleta','bicicleta'] #PALAVRAS
word_chose = random.choice(words) #ESCOLHE UMA PALAVRA ALEATÓRIA
letters_usuario = [] #LISTA DE LETRAS CERTAS DIGITADAS PELO USUÁRIO
cond = 0 #CONTADOR DE TENTATIVAS ERRADASs




print('JOGO DA FORCA')


while True:
    win = True
    letter = input('\nDigite uma letra ou a palavra toda: ').lower()       
    

    if len(letter) > 1:
        if letter == word_chose:   #SE ESCREVER A PALAVRA TODA, VENCE
            print(word_chose)
            print('VOCÊ VENCEU!!')
            break
        else:
            print('PALAVRA ERRADA')
            cond += 1
    else:
        if letter in letters_usuario:
            print('Você ja tentou essa letra!')

        letters_usuario.append(letter)

        if letter not in word_chose:
            cond +=1
            print('Não consta essa letra na Palavra escolhida!')
    
        for l in word_chose:     #PRA CADA LETRA NA PALAVRA ESCOLHIDA, VERIFICA SE A LETRA JA ESTA ENTRE AS TENTATIVAS
            if l not in letters_usuario:    #SE NÃO ESTIVER, BOOLEANO WIN FICA FALSE
                win = False
                break
        if win:                 #SE FICAR TRUE, ACERTOU TODAS AS LETRAS
            print(word_chose)
            print('VOCÊ VENCEU!!')
            break
    
    for l in word_chose:      #MOSTRA PARA O USUÁRIO AS LETRAS QUE FORA CERTAS E QUAIS FALTAM
        if l in letters_usuario:
            print(l, end =' ')
        else:
            print('-', end=' ')


    if cond == 7:           #SE ERRAR 7 VEZES, PERDE
        print('\n**FORCA - VOCÊ PERDEU**')
        print(f'Palavra Escolhida: {word_chose}')
        break

