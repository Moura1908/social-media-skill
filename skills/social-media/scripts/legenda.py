"""Inspecione uma legenda em português pela entrada padrão, sem editar o original."""
import argparse
import json
import re
import sys
import unicodedata


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previa", type=int, help="janela aproximada em caracteres")
    parser.add_argument("--limite", type=int, help="limite confirmado pelo operador")
    parser.add_argument("--termo", action="append", default=[], help="termo de busca, repetível")
    args = parser.parse_args()
    if any(n is not None and n < 1 for n in (args.previa, args.limite)):
        parser.error("use tamanhos positivos")
    texto = sys.stdin.read().removesuffix("\n")
    if not texto.strip():
        parser.error("legenda vazia")
    url = re.compile(r"(?:https?://|www\.)\S+", re.I)
    corpo = unicodedata.normalize("NFC", url.sub(" ", texto))
    acoes = re.findall(
        r"\b(?:salve|salva|guarde|envie|manda|mande|compartilhe|comente|responda|"
        r"acesse|clique|toque|siga|marque|confira|baixe|inscreva-se|leia|visite)\b",
        corpo, re.I)
    alertas = []
    if not texto.splitlines()[0].strip():
        alertas.append("primeira linha vazia")
    if args.limite and len(texto) > args.limite:
        alertas.append("acima do limite informado")
    if len(acoes) > 1:
        alertas.append("conferir se os verbos disputam a mesma ação")
    resultado = dict(caracteres=len(texto), previa=texto[:args.previa] if args.previa else None,
                     hashtags=re.findall(r"(?<!\w)#\w+", corpo),
                     mencoes=re.findall(r"(?<!\w)@[\w.]+", corpo), links=url.findall(texto),
                     acoes=acoes, alertas=alertas,
                     termos_ausentes=[t for t in args.termo if t.casefold() not in corpo.casefold()])
    print(json.dumps(resultado, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
