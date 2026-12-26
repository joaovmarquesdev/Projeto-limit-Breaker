from datetime import date, datetime

import cores
from dieta import refeicoes
from armazenamento import salvar_json
from valores import decimal, numero

def nome(pergunta):
    texto = " ".join(cores.entrada(pergunta).split())

    if not texto:
        raise ValueError("Preencha o nome.")

    return texto.casefold()


def confirmar():
    return cores.entrada("Confirmar? (s/n): ").lower() == "s"


def escolher(lista):
    texto = cores.entrada("Número: ")

    if not texto.isdecimal() or not 1 <= int(texto) <= len(lista):
        raise ValueError("Número inválido.")

    return int(texto) - 1


def excluir_treino(dados, arquivo):
    registros = dados["registros"].copy()

    if not registros:
        print("Nenhum treino registrado.")
        return

    cores.titulo("EXCLUIR TREINO")

    for i, item in enumerate(registros, 1):
        print(i, item["data"], item["status"], item.get("atividade", ""))

    indice = escolher(registros)

    print("Excluir o treino de", registros[indice]["data"], "?")

    if confirmar():
        registros.pop(indice)

        novo = dados.copy()
        novo["registros"] = registros

        salvar_json(arquivo, novo)
        dados.update(novo)

        cores.sucesso("Treino excluído com sucesso.")


def data_carga(item):
    return item["data"]


def cargas(plano, arquivo):
    cores.titulo("PROGRESSÃO DE CARGAS")

    exercicio = nome("Exercício: ")
    lista = plano["cargas"]
    itens = []

    for item in lista:
        if item["exercicio"] == exercicio:
            itens.append(item)

    itens.sort(key=data_carga)

    anterior = None

    if not itens:
        print("Nenhuma carga registrada.")

    for i, item in enumerate(itens, 1):
        peso = item["peso"]
        dia = date.fromisoformat(item["data"])

        print(f"\n[{i}] {dia:%d/%m/%Y}")
        print(f"Carga: {decimal(peso)} kg")
        print(f"Séries: {item['series']} x {item['reps']}")

        if anterior is not None:
            diferenca = peso - anterior
            print(f"Variação: {decimal(diferenca)} kg")

        anterior = peso

    cores.linha()
    cores.opcao(1, "Registrar carga")
    cores.opcao(2, "Excluir carga")
    cores.opcao(0, "Voltar")
    cores.linha()

    opcao = cores.entrada("Escolha uma opção: ")

    if opcao == "1":
        texto = cores.entrada("Data (DD/MM/AAAA ou Enter para hoje): ")

        if texto:
            dia = datetime.strptime(texto, "%d/%m/%Y").date()
        else:
            dia = date.today()

        if dia > date.today():
            raise ValueError("Não é possível registrar uma data futura.")

        peso = numero(cores.entrada("Carga em kg: "), 0)
        series = int(cores.entrada("Séries: "))
        reps = int(cores.entrada("Repetições por série: "))

        if series < 1 or reps < 1:
            raise ValueError("Informe números positivos.")

        lista.append({
            "exercicio": exercicio,
            "data": dia.isoformat(),
            "peso": peso,
            "series": series,
            "reps": reps
        })

    elif opcao == "2":
        if not itens:
            cores.erro("Nenhuma carga para excluir.")
            return

        item = itens[escolher(itens)]

        if not confirmar():
            return

        lista.remove(item)

    elif opcao == "0":
        return

    else:
        cores.erro("Opção inválida.")
        return

    salvar_json(arquivo, plano)
    cores.sucesso("Histórico de cargas atualizado.")