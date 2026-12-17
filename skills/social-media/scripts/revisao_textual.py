"""Mostre indícios de linguagem vaga por linha, sem substituir palavras."""
import argparse
import json
import re
import sys

PADROES = {
    "promessa vaga": r"\b(?:segredo do sucesso|mude sua vida|resultados incríveis|outro patamar)\b",
    "preâmbulo": r"\b(?:no vídeo de hoje|hoje eu vou te mostrar|sem mais delongas)\b",
    "suspense": r"\b(?:você não vai acreditar|assista até o fim|pare de rolar)\b",
    "generalização": r"\b(?:todo mundo sabe|ninguém te conta|sempre funciona)\b",
    "caractere a conferir": r"[\u200b\ufeff\u00ad]",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evitar", action="append", default=[], help="termo da marca, repetível")
    args = parser.parse_args()
    texto = sys.stdin.read()
    if not texto.strip():
        parser.error("texto vazio")
    padroes = PADROES.copy()
    for termo in args.evitar:
        if not termo.strip():
            parser.error("termo vazio")
        padroes["léxico: " + termo] = r"(?<!\w)" + re.escape(termo.strip()) + r"(?!\w)"
    achados = []
    for numero, linha in enumerate(texto.splitlines(), 1):
        trecho = re.sub(r"(?:https?://|www\.)\S+|\S+@\S+", " ", linha, flags=re.I)
        for motivo, padrao in padroes.items():
            for item in re.finditer(padrao, trecho, re.I):
                achados.append(dict(linha=numero, trecho=item[0], motivo=motivo))
    print(json.dumps({"achados": achados}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
