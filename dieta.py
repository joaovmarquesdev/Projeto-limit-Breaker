from datetime import date, datetime
from textwrap import fill

import cores
from armazenamento import salvar_json


def separar(linha):
    linha = linha.strip(" ").strip("|")
    campos = linha.replace("\t", "|").split("|")

    if len(campos) != 3:
        raise ValueError("Use três colunas.")

    hora, nome, comida = [campo.strip() for campo in campos]

    if not nome or not comida:
        raise ValueError("Preencha a refeição e os alimentos.")

    try:
        hora = datetime.strptime(hora.replace("h", ":"), "%H:%M")
    except ValueError:
        raise ValueError("Horário inválido. Exemplo: 08:30")

    return [hora.strftime("%H:%M"), nome, comida]


def importar():
    print("Hora | Refeição | Alimentos e porções")
    print("Cole a tabela e digite FIM em uma linha separada.")

    novas = []
    erros = 0
    linha_numero = 0

    while True:
        linha = input().strip(" ")
        linha_numero += 1

        if linha.casefold() == "fim":
            break

        if not linha.strip() or not linha.strip("|-: "):
            continue

        primeira = linha.strip("|").replace("\t", "|").split("|")[0]

        if primeira.strip().casefold() in ("hora", "horário", "horario"):
            continue

        try:
            item = separar(linha)

            if item not in novas:
                novas.append(item)

        except ValueError as erro:
            cores.erro(f"Linha {linha_numero}: {erro}")
            erros += 1

    if erros or not novas:
        raise ValueError("Tabela não importada. Confira as linhas e tente novamente.")

    return novas


def mostrar(lista, feitas):
    if not lista:
        print("Nenhuma refeição cadastrada.")

    for i, item in enumerate(lista, 1):
        hora, nome, comida = item

        marca = "X" if item in feitas else " "

        print(f"{i}. [{marca}] {hora} | {nome}")

        print(fill(comida, width=68, initial_indent="   ",
                   subsequent_indent="   "))


def selecionar(lista):
    texto = cores.entrada("Número da refeição: ")

    if not texto.isdecimal() or not 1 <= int(texto) <= len(lista):
        raise ValueError("Escolha um número da lista.")

    return int(texto) - 1


def atualizar(lista, opcao):
    nova = lista.copy()

    if opcao in ("1", "2"):
        if opcao == "2":
            nova = []

        for item in importar():
            if item not in nova:
                nova.append(item)

    else:
        indice = selecionar(lista)

        if opcao == "3":
            item = separar(cores.entrada("Hora | Refeição | Alimentos e porções: "))

            if item in nova and item != nova[indice]:
                raise ValueError("Essa refeição já existe.")

            nova[indice] = item

        else:
            nova.pop(indice)

    return sorted(nova)


def refeicoes(plano, arquivo):
    opcoes = (
        "Adicionar refeições",
        "Substituir plano inteiro",
        "Editar refeição",
        "Excluir refeição",
        "Marcar ou desmarcar hoje"
    )

    while True:
        hoje = date.today()
        lista = plano["refeicoes"]
        historico = plano.get("refeicoes_feitas", {})
        feitas = historico.get(hoje.isoformat(), []).copy()

        cores.titulo(f"ALIMENTAÇÃO | {hoje:%d/%m/%Y}")

        mostrar(lista, feitas)

        total = sum(1 for item in lista if item in feitas)

        print(f"Hoje: {total} de {len(lista)} refeições marcadas.")

        for i, texto in enumerate(opcoes, 1):
            cores.opcao(i, texto)

        cores.opcao(0, "Voltar")
        opcao = cores.entrada("Escolha: ")

        if opcao == "0":
            return

        novo = plano.copy()

        try:
            if opcao == "5":
                item = lista[selecionar(lista)]

                if item in feitas:
                    feitas.remove(item)
                else:
                    feitas.append(item)

                novo["refeicoes_feitas"] = historico.copy()
                novo["refeicoes_feitas"][hoje.isoformat()] = feitas

            elif opcao in ("1", "2", "3", "4"):
                nova = atualizar(lista, opcao)

                if nova == lista:
                    print("Nenhuma alteração.")
                    continue

                cores.titulo("PRÉVIA DO PLANO")
                mostrar(nova, feitas)

                if cores.entrada("Salvar este plano? (s/n): ").lower() != "s":
                    print("Alteração cancelada.")
                    continue

                novo["refeicoes"] = nova

            else:
                cores.erro("Opção inválida.")
                continue

        except ValueError as erro:
            cores.erro(str(erro))
            continue

        salvar_json(arquivo, novo)
        plano.update(novo)

        cores.sucesso("Alteração salva.")


if __name__ == "__main__":
    import planejamento

    planejamento.executar("alimentacao")