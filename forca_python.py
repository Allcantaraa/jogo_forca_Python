import random

palavra = [
    "casa", "carro", "livro", "janela", "porta", "computador", "telefone", "cadeira", "mesa", "sofa",
    "caneta", "lapis", "papel", "caderno", "quadro", "parede", "teclado", "mouse", "mochila", "oculos",
    "relogio", "sapato", "camisa", "calça", "meia", "bone", "bola", "chuva", "vento", "nuvem",
    "sol", "lua", "estrela", "ceu", "mar", "rio", "lago", "montanha", "floresta", "arvore",
    "flor", "grama", "terra", "pedra", "fogo", "agua", "neve", "gelo", "areia", "ilha"
]

letras_usuario = []
chances = 5

palavra = random.choice(palavra)

ganhou = False

while True :

    for letra in palavra:
        if letra.lower() in letras_usuario :
            print(letra, end=' ')
        else:
            print("_", end=' ')
    print(f"Você tem {chances} chances")
    tentativa = input("Escolha uma letra: ")
    letras_usuario.append(tentativa.lower())

    if tentativa.lower() not in palavra.lower() :
        chances -= 1

    ganhou = True
    for letra in palavra :
        if letra.lower() not in letras_usuario :
            ganhou = False

    if chances == 0 or ganhou :
        break

if ganhou : 
    print(f"Parabéns por encontrar a palavra: {palavra}")
else :
    print(f"Você perdeu, a palavra era: {palavra}")