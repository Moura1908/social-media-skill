"""Estime uma sequência de falas e intervalos silenciosos via entrada padrão."""
import argparse
import json
import math
import re
import sys


def positivo(valor):
    try:
        numero = float(valor.replace(",", "."))
    except ValueError:
        raise argparse.ArgumentTypeError("use segundos ou velocidade em números") from None
    if not math.isfinite(numero) or numero <= 0:
        raise argparse.ArgumentTypeError("use um número positivo finito")
    return numero


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ppm", required=True, type=positivo, help="palavras por minuto")
    parser.add_argument("--alvo", type=positivo, help="duração desejada em segundos")
    args = parser.parse_args()
    tempo = 0.0
    trechos = []
    for indice, linha in enumerate(sys.stdin, 1):
        linha = linha.strip()
        if not linha:
            continue
        palavras = 0
        tipo = "fala"
        if linha.startswith("["):
            marca = re.fullmatch(r"\[(pausa|cena) (\d+(?:[.,]\d+)?)\]", linha)
            if not marca:
                parser.error(f"linha {indice}: use [pausa 1] ou [cena 2,5]")
            tipo = marca[1]
            try:
                duracao = positivo(marca[2])
            except argparse.ArgumentTypeError as erro:
                parser.error(str(erro))
        else:
            palavras = len(re.findall(r"\w+(?:[-’']\w+)*", linha))
            if not palavras:
                parser.error(f"linha {indice}: falta fala ou marca de cena")
            duracao = palavras * 60 / args.ppm
        if not math.isfinite(tempo + duracao):
            parser.error("duração fora da faixa numérica")
        trechos.append(dict(linha=indice, tipo=tipo, palavras=palavras,
                            inicio_s=round(tempo, 3), fim_s=round(tempo + duracao, 3)))
        tempo += duracao
    if not trechos:
        parser.error("envie o roteiro pela entrada padrão")
    resultado = dict(trechos=trechos, total_s=round(tempo, 3))
    if args.alvo:
        resultado["excesso_s"] = round(max(0, tempo - args.alvo), 3)
    print(json.dumps(resultado, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
