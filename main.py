import uteis.forca
import uteis.verificacoes
letras = []
adicoes = []
palavras = []
while True:
    uteis.forca.titulo('Jogo da Forca')
    print("""Dificuldades:
(1) Fácil - 6 vidas
(2) Médio - 3 vidas
(3) Difícil - 2 vidas
    """)
    while True:
        vidas = input('Qual dificuldade você escolhe? ')
        if vidas in '123':
            vidas = int(vidas)
            break
        print('Informe uma dificuldade válida.')
    print('Muito bem! Começando o jogo.')
    while True:
        palavra = uteis.verificacoes.gerapalavra()
        if palavra.lower() not in palavras:
            dica = uteis.verificacoes.geradica(palavra)
            palavra = palavra.lower()
            palavras.append(palavra)
            break
    erro = 0
    if vidas == 1:
        vidas = 6
    elif vidas == 2:
        vidas = 3
    else:
        vidas = 2
    dif = vidas
    letras.clear()
    while True:
        adicoes.clear()
        print(uteis.forca.forca(erro))
        uteis.verificacoes.exibirresultado(palavra, letras)
        if uteis.verificacoes.verificasepalavraestacompleta(palavra, letras):
            print('\033[0;32mPARABÉNS!!! VOCÊ GANHOU!!!\033[m')
            break
        elif vidas == 0:
            print(f'\033[0;31mQue pena! Infelizmente você perdeu. A palavra correta era {palavra}\033[m')
            break
        while True:
            adicoes.clear()
            print(f'A dica é: \033[0;32m{dica.capitalize()}\033[m')
            palpite = str(input('Qual seu palpite? ')).lower().strip()
            if palpite not in letras:
                if palpite in 'caeiou':
                    match palpite:
                        case 'c':
                            adicoes = ['ç', 'c']
                        case 'a':
                            adicoes = ['ã', 'á', 'à', 'â', 'a']
                        case 'e':
                            adicoes = ['é', 'è', 'ê', 'e']
                        case 'i':
                            adicoes = ['í', 'ì', 'î', 'i']
                        case 'o':
                            adicoes = ['ó', 'ò', 'õ', 'ô', 'o']
                        case 'u':
                            adicoes = ['ú', 'ù', 'û', 'u']
                    for i in adicoes:
                        letras.append(i)
                else:
                    letras.append(palpite)
                if palpite.strip() == '':
                    pass
                elif uteis.verificacoes.verificaletra(palavra, palpite, adicoes):
                    if len(palpite) > 1:
                        print(f'\033[0;32mCorreto! A palavra é: {palpite.capitalize()}!\033[m')
                    else:
                        print(f'\033[0;32mCorreto! A letra {palpite} está na palavra.\033[m')
                    break
                else:
                    if dif == 6:
                        erro += 1
                    elif dif == 3:
                        erro += 2
                    else:
                        erro += 3
                    vidas -= 1
                    print(f'\033[0;31mPalpite errado! Você tem {vidas} vidas.\033[m')
                    print()
                    break
            elif palpite in letras:
                print(f'\033[0;33mVocê já tentou a letra {palpite}. Tente outra letra.\033[m')
    while True:
        loop = str(input('Deseja continuar jogando? [S/N] '))
        if loop in 'SsNn':
            break
        print('Informe uma intenção válida.')
    print()
    if loop in 'Nn':
        break
