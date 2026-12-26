from datetime import date
from pathlib import Path

import cores
import planejamento
from armazenamento import carregar_json, salvar_json
from planejamento import confirmar, entrada

ARQUIVO = Path(__file__).with_name("dados_treinos.json")
DIAS = ("Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo")
STATUS = ("Concluído", "Parcial", "Descanso")
OPCOES = (
    "Rotina semanal", "Editar rotina", "Registrar hoje", "Histórico",
    "Resumo semanal", "Editar registro", "Excluir registro",
    "Progressão de carga", "Plano alimentar"
)


def carregar():
    if not ARQUIVO.exists():
        return {"rotina": ["Não definido"] * 7, "registros": []}
    dados = carregar_json(ARQUIVO)
    rotina = dados["rotina"]
    if not isinstance(rotina, list) or len(rotina) != 7:
        raise ValueError("A rotina precisa ter sete dias.")
    if not all(isinstance(dia, str) for dia in rotina):
        raise ValueError("Atividade inválida na rotina.")
    if not isinstance(dados["registros"], list):
        raise ValueError("Histórico inválido.")
    datas = set()
    for item in dados["registros"]:
        dia = date.fromisoformat(item["data"])
        if dia in datas:
            raise ValueError(f"Dois registros em {dia:%d/%m/%Y}.")
        datas.add(dia)
        if item["status"] not in STATUS:
            raise ValueError("Status inválido.")
        if not isinstance(item["atividade"], str) or not isinstance(item["observacao"], str):
            raise ValueError("Registro de treino inválido.")
    return dados


def salvar(dados, campo, lista, mensagem):
    novo = dados.copy()
    novo[campo] = lista
    salvar_json(ARQUIVO, novo)
    dados.update(novo)
    cores.sucesso(mensagem)


def escolher(pergunta, total):
    while True:
        texto = entrada(pergunta + " (0 para voltar): ")
        if texto == "0":
            return None
        if texto.isdecimal() and len(texto) <= 9 and 1 <= int(texto) <= total:
            return int(texto) - 1
        cores.erro(f"Escolha um número entre 1 e {total}.")


def rotina(dados, editar=False):
    cores.titulo("ROTINA SEMANAL")
    semana = dados["rotina"].copy()
    for i, dia in enumerate(DIAS):
        cores.opcao(i + 1, f"{dia} | {semana[i]}")
    if editar:
        indice = escolher("Dia para alterar", 7)
        if indice is None:
            return
        texto = entrada("Nova atividade (Enter mantém a atual): ")
        if texto and texto != semana[indice]:
            semana[indice] = texto
            salvar(dados, "rotina", semana, f"Rotina de {DIAS[indice]} atualizada.")


def treino_hoje(dados):
    hoje = date.today()
    print(f"{DIAS[hoje.weekday()]} | {hoje:%d/%m/%Y}")
    print("Planejado:", dados["rotina"][hoje.weekday()])
    for item in dados["registros"]:
        if date.fromisoformat(item["data"]) == hoje:
            print(f"Registrado: {item['status']} | {item['atividade']}")
            return item
    return None


def registrar(dados, anterior=None):
    dia = date.fromisoformat(anterior["data"]) if anterior else date.today()
    cores.titulo(f"TREINO | {dia:%d/%m/%Y}")
    for i, estado in enumerate(STATUS, 1):
        cores.opcao(i, estado)
    indice = escolher("Status do dia", len(STATUS))
    if indice is None:
        return
    estado = STATUS[indice]
    sugestao = "Descanso" if estado == "Descanso" else dados["rotina"][dia.weekday()]
    if anterior:
        mudou_descanso = (anterior["status"] == "Descanso") != (estado == "Descanso")
        if not mudou_descanso:
            sugestao = anterior["atividade"]
    if sugestao == "Não definido" or (sugestao == "Descanso" and estado != "Descanso"):
        sugestao = ""
    pergunta = f"Atividade (Enter usa {sugestao}): " if sugestao else "Atividade: "
    atividade = entrada(pergunta) or sugestao
    while not atividade:
        atividade = entrada("Informe a atividade realizada: ")
    pergunta = "Observação (Enter mantém, - apaga): " if anterior else "Observação: "
    nota = entrada(pergunta)
    item = anterior.copy() if anterior else {"data": dia.isoformat()}
    item["status"] = estado
    item["atividade"] = atividade
    item["observacao"] = "" if nota == "-" else nota or item.get("observacao", "")
    registros = dados["registros"].copy()
    if anterior:
        confirmar(f"Atualizar {dia:%d/%m/%Y} para {estado} | {atividade}?")
        registros[registros.index(anterior)] = item
    else:
        registros.append(item)
    salvar(dados, "registros", registros, f"{dia:%d/%m/%Y} salvo: {estado} | {atividade}.")


def data_registro(item):
    return date.fromisoformat(item["data"])


def historico(dados, opcao):
    cores.titulo("HISTÓRICO DE TREINOS")
    lista = sorted(dados["registros"], key=data_registro, reverse=True)
    if not lista:
        print("Nenhum treino registrado.")
        return
    for i, item in enumerate(lista, 1):
        cores.opcao(i, f"{data_registro(item):%d/%m/%Y} | {item['status']} | {item['atividade']}")
        if item["observacao"]:
            print("   Observação:", item["observacao"])
    if opcao == "4":
        return
    indice = escolher("Número do registro", len(lista))
    if indice is None:
        return
    item = lista[indice]
    if opcao == "6":
        registrar(dados, item)
    else:
        dia = data_registro(item).strftime("%d/%m/%Y")
        confirmar(f"Excluir {dia} | {item['atividade']} e manter as cargas?")
        registros = dados["registros"].copy()
        registros.remove(item)
        salvar(dados, "registros", registros, f"Registro de {dia} excluído. Cargas mantidas.")


def resumo(dados):
    cores.titulo("RESUMO DA SEMANA")
    hoje = date.today()
    totais = dict.fromkeys(STATUS, 0)
    for item in dados["registros"]:
        dia = data_registro(item)
        if 0 <= (hoje - dia).days <= hoje.weekday():
            totais[item["status"]] += 1
    for estado, total in totais.items():
        print(f"{estado}: {total} dia(s)")
    print("Dias sem registro até hoje:", hoje.weekday() + 1 - sum(totais.values()))


def executar_treinos():
    try:
        dados = carregar()
        while True:
            cores.titulo("MEUS TREINOS")
            atual = treino_hoje(dados)
            for i, texto in enumerate(OPCOES, 1):
                cores.opcao(i, texto)
            cores.opcao(0, "Voltar")
            try:
                opcao = entrada("Escolha: ")
                if opcao == "0":
                    return
                if opcao in ("1", "2"):
                    rotina(dados, opcao == "2")
                elif opcao == "3":
                    registrar(dados, atual)
                elif opcao in ("4", "6", "7"):
                    historico(dados, opcao)
                elif opcao == "5":
                    resumo(dados)
                elif opcao in ("8", "9"):
                    planejamento.executar("cargas" if opcao == "8" else "alimentacao")
                else:
                    cores.erro("Opção inválida.")
            except (ValueError, OSError) as erro:
                cores.erro(str(erro))
    except (OSError, ValueError, KeyError, TypeError) as erro:
        cores.erro(f"Erro nos treinos: {erro}")
    except (KeyboardInterrupt, EOFError):
        print("\nTreinos encerrados.")


if __name__ == "__main__":
    executar_treinos()