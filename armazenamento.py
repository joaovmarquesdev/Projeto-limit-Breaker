import json


def carregar_json(arquivo):
    return json.loads(arquivo.read_text(encoding="utf-8"))


def salvar_json(arquivo, dados):
    temp = arquivo.with_suffix(".tmp")

    conteudo = json.dumps(dados, indent=4, ensure_ascii=False)

    temp.write_text(conteudo, encoding="utf-8")
    temp.replace(arquivo)