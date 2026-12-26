from copy import deepcopy
from datetime import date, datetime
from pathlib import Path
import re

import atividades
import cores
from valores import numero
from armazenamento import carregar_json, salvar_json

ARQUIVO = Path(__file__).with_name("dados_planejamento.json")


def entrada(pergunta):
    texto = " ".join(cores.entrada(pergunta).split())

    if texto.casefold() == "/voltar":
        raise ValueError("Operação cancelada.")

    return texto


def confirmar(pergunta):
    while True:
        resposta = entrada(pergunta + " (s/n): ").casefold()

        if resposta in ("s", "sim"):
            return

        if resposta in ("n", "não", "nao", ""):
            raise ValueError("Operação cancelada.")

        cores.erro("Responda sim ou não.")


def dinheiro(valor):
    reais, centavos = divmod(abs(valor), 100)
    inteiro = f"{reais:,}".replace(",", ".")
    sinal = "-" if valor < 0 else ""

    return f"R$ {sinal}{inteiro},{centavos:02d}"


def ler_valor(campo, minimo=1, manter=None):
    if manter is not None:
        campo += f" (Enter mantém {dinheiro(manter)})"

    while True:
        texto = entrada(campo + ": R$ ")

        if not texto and manter is not None:
            return manter

        texto = texto.upper().removeprefix("R$").strip()

        # Reconhece valores como 1.250,90.
        if re.fullmatch(r"[0-9]{1,3}(\.[0-9]{3})+,[0-9]{1,2}", texto):
            texto = texto.replace(".", "")

        elif "." in texto and "," in texto:
            cores.erro("Confira os separadores. Exemplo: 1.250,90.")
            continue

        try:
            return numero(texto, minimo)

        except ValueError:
            cores.erro(
                f"Use um valor a partir de {dinheiro(minimo)}. Exemplo: 25,90."
            )


def abrir():
    plano = {
        "metas": {},
        "limites": {},
        "cargas": [],
        "refeicoes": []
    }

    dados = carregar_json(ARQUIVO) if ARQUIVO.exists() else plano

    for chave in plano:
        if not isinstance(dados[chave], type(plano[chave])):
            raise ValueError("Dados inválidos em " + chave)

    return dados


def escolher_mes():
    while True:
        texto = entrada("Mês (MM/AAAA ou Enter para o atual): ")
        texto = texto.replace(" ", "")

        if not texto:
            return date.today().strftime("%m/%Y")

        try:
            return datetime.strptime(texto, "%m/%Y").strftime("%m/%Y")

        except ValueError:
            cores.erro("Mês inválido. Exemplo: 01/2027")


def gastos(dados, mes):
    total = 0

    for item in dados["movimentacoes"]:
        if item["tipo"] != "despesa" or item.get("categoria") == "Ajuste de saldo":
            continue

        dia = datetime.strptime(item["data"], "%d/%m/%Y %H:%M")

        if dia.strftime("%m/%Y") == mes:
            total += item["valor"]

    return total


def mostrar(plano, dados, mes, aviso=""):
    cores.titulo(f"ORÇAMENTO | {mes}")

    gasto = gastos(dados, mes)
    limite = plano["limites"].get(mes)
    atual = dados["saldo_atual"]

    print("Saldo atual da carteira:", dinheiro(atual))
    print("Despesas do mês:", dinheiro(gasto))

    if limite is None:
        print("Limite não definido.")

    else:
        restante = limite - gasto

        print("Limite mensal:", dinheiro(limite))

        if restante < 0:
            cores.erro("Limite excedido em " + dinheiro(abs(restante)))
        else:
            print("Restante do orçamento:", dinheiro(restante))

    if mes == date.today().strftime("%m/%Y"):
        disponivel = atual if limite is None else min(atual, limite - gasto)
        print("Disponível para gastar hoje:", dinheiro(max(0, disponivel)))

    cores.titulo("MINHAS METAS")

    if aviso:
        cores.sucesso(aviso)

    if not plano["metas"]:
        print("Nenhuma meta cadastrada.")

    for nome, (alvo, guardado) in plano["metas"].items():
        if type(alvo) is not int or type(guardado) is not int or alvo <= 0 or guardado < 0:
            raise ValueError("Confira a meta " + nome)

        percentual = 100 * guardado / alvo

        if guardado < alvo:
            percentual = min(percentual, 99.9)

        progresso = f"{percentual:.1f}%".replace(".", ",")

        print(f"{nome.upper()} | {progresso}")
        print(dinheiro(guardado), "de", dinheiro(alvo))

        if guardado >= alvo:
            cores.sucesso("Meta alcançada!")
        else:
            print("Faltam:", dinheiro(alvo - guardado))

        cores.linha()


def chave(nome):
    return "".join(nome.split()).casefold()


def buscar_meta(metas):
    texto = entrada("Nome da meta: ")

    if not texto:
        raise ValueError("Informe o nome da meta.")

    if texto in metas:
        return texto

    iguais = [nome for nome in metas if chave(nome) == chave(texto)]

    if len(iguais) > 1:
        raise ValueError(
            "Digite o nome exato de uma destas metas: " + ", ".join(iguais)
        )

    return iguais[0] if iguais else texto


def alterar_meta(metas, opcao):
    nome = buscar_meta(metas)

    if opcao == "2":
        anterior, total = metas.get(nome, (None, None))

        if nome in metas:
            confirmar(f"Atualizar {nome}?")

        alvo = ler_valor("Objetivo", manter=anterior)
        guardado = ler_valor("Total já guardado", 0, total)

        metas[nome] = [alvo, guardado]

        return f"Meta {nome} salva. Objetivo de {dinheiro(alvo)}."

    if nome not in metas:
        raise ValueError("Meta não encontrada. Confira o nome ou use a opção 2.")

    alvo, guardado = metas[nome]

    if opcao == "3":
        confirmar(f"Excluir {nome} com {dinheiro(guardado)}?")
        del metas[nome]

        return f"Meta {nome} excluída."

    print(f"{nome} | Guardado: {dinheiro(guardado)}")

    if opcao == "5":
        valor = ler_valor("Quanto deseja adicionar?")

        metas[nome] = [alvo, guardado + valor]

        return f"+ {dinheiro(valor)} adicionado à meta {nome.upper()}."

    if not guardado:
        raise ValueError("Essa meta ainda não tem dinheiro guardado.")

    valor = ler_valor("Quanto deseja retirar?")

    if valor > guardado:
        raise ValueError("Você só pode retirar até " + dinheiro(guardado))

    metas[nome] = [alvo, guardado - valor]

    return f"- {dinheiro(valor)} retirado da meta {nome.upper()}."


def financeiro(plano, dados):
    print("Use /voltar para cancelar. Metas não alteram o saldo da carteira.")

    mes = escolher_mes()
    aviso = ""

    opcoes = (
        "Definir limite mensal",
        "Criar ou atualizar meta",
        "Excluir meta",
        "Consultar outro mês",
        "Adicionar à meta",
        "Retirar da meta"
    )

    while True:
        mostrar(plano, dados, mes, aviso)
        aviso = ""

        for i, texto in enumerate(opcoes, 1):
            cores.opcao(i, texto)

        cores.opcao(0, "Voltar à carteira")

        try:
            opcao = entrada("Escolha: ")

            if opcao == "0":
                return

            if opcao == "4":
                mes = escolher_mes()
                continue

            novo = deepcopy(plano)

            if opcao == "1":
                limite = ler_valor("Limite", 0)
                novo["limites"][mes] = limite

                mensagem = f"Limite de {mes} definido em {dinheiro(limite)}."

            elif opcao in ("2", "3", "5", "6"):
                mensagem = alterar_meta(novo["metas"], opcao)

            else:
                raise ValueError("Opção inválida.")

            salvar_json(ARQUIVO, novo)
            plano.update(novo)
            aviso = mensagem

        except (ValueError, OSError) as erro:
            cores.erro(str(erro))


def executar(area, dados=None, arquivo=None):
    try:
        if area == "financeiro":
            financeiro(abrir(), dados)

        elif area == "excluir":
            atividades.excluir_treino(dados, arquivo)

        elif area == "cargas":
            atividades.cargas(abrir(), ARQUIVO)

        elif area == "alimentacao":
            atividades.refeicoes(abrir(), ARQUIVO)

        else:
            cores.erro("Área desconhecida.")

    except (ValueError, KeyError, TypeError, OSError, AttributeError) as erro:
        cores.erro(str(erro))