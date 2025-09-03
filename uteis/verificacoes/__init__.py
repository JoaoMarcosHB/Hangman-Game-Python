# -*- coding: utf-8 -*-
import random
from time import sleep


def verificaletra(palavra, letra, adicoes):
    return verificapalpite(palavra, letra) or verificaadicoes(palavra, adicoes)



def verificapalpite(palavra, palpite):
    if len(palpite) > 1:
        return palpite.lower() == palavra.lower()
    else:
        return str(palpite) in palavra


def verificaadicoes(palavra, adicoes):
    auxiliar = False
    for c in adicoes:
        if c in palavra:
            auxiliar = True
    return auxiliar


def gerapalavra():
    file = open('palavras.txt', encoding="utf-8")
    alltext = file.read()
    n = 1
    words = list(map(str, alltext.split()))
    while n % 2 != 0:
        n = random.randint(0, len(words)-1)
    p1 = words[n]
    return p1


def geradica(palavra):
    file = open('palavras.txt', encoding="utf-8")
    alltext = file.read()
    words = list(map(str, alltext.split()))
    dica = words[words.index(palavra)+1]
    return dica


def verificasepalavraestacompleta(palavra, letras):
    palavra = str(palavra)
    auxiliar = palavra
    for letter in letras:
        if len(letter) > 1 and letter.lower() == palavra.lower():
            return True
        for c in auxiliar:
            if letter == c:
                auxiliar = auxiliar.replace(letter, '')
    return len(palavra) == 0


def exibirresultado(palavra, letras):
    extensao = palavra.capitalize()
    auxiliar = letras.copy()
    for l in auxiliar:
        if len(l) > 1 and l.lower() == palavra.lower():
            for c in l:
                auxiliar.append(c)
            break
    for i in range(0, len(palavra)):
        if palavra[i] in auxiliar:
            print(extensao[i], end='')
        else:
            print('_', end='')
        print(' ', end='')
        sleep(0.2)
    print()

