import cores
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from armazenamento import carregar_json, salvar_json


ARQUIVO = Path(__file__).with_name("dados_carteira.json")
DATA = "%d/%m/%Y %H:%M"
AJUSTE = "Ajuste de saldo"


def moeda(valor):
    texto = f"{Decimal(valor) / 100:.2f}"
    return "R$ " + texto.replace(".", ",")


def ler_valor(mensagem, minimo=1):
    while True:
        texto = cores.entrada(mensagem).replace(",", ".")
        partes = texto.split(".")

        if len(partes) <= 2 and len(partes[0]) <= 9:
            if all(p.isascii() and p.isdigit() for p in partes):
                if len(partes) == 1 or len(partes[1]) <= 2:
                    valor = int(Decimal(texto) * 100)

                    if valor >= minimo:
                        return valor

        cores.erro("Digite um valor válido.")


def saldo(dados):
    total = dados["saldo_inicial"]

    for item in dados["movimentacoes"]:
        if item["tipo"] == "receita":
            total += item["valor"]
        elif item["tipo"] == "despesa":
            total -= item["valor"]
        else:
            raise ValueError("Tipo de movimentação inválido.")

    return total


def carregar():
    if ARQUIVO.exists():
        dados = carregar_json(ARQUIVO)

        if type(dados["saldo_inicial"]) is not int:
            raise ValueError("Saldo inicial inválido.")

        if not isinstance(dados["movimentacoes"], list):
            raise ValueError("Histórico inválido.")

        for item in dados["movimentacoes"]:
            if type(item["valor"]) is not int or item["valor"] <= 0:
                raise ValueError("Valor inválido no histórico.")

            datetime.strptime(item["data"], DATA)

        return dados

    inicial = ler_valor("Saldo inicial: R$ ", 0)

    dados = {
        "saldo_inicial": inicial,
        "movimentacoes": []
    }

    salvar_json(ARQUIVO, dados)
    return dados


def salvar(dados, movimentos):
    novo = dados.copy()
    novo["movimentacoes"] = movimentos

    if saldo(novo) < 0:
        cores.erro("Saldo insuficiente para essa alteração.")
        return

    salvar_json(ARQUIVO, novo)
    dados.update(novo)

    cores.sucesso("Alteração salva com sucesso.")


def registrar(dados, tipo, valor=None):
    if valor is None:
        cores.titulo(f"REGISTRAR {tipo.upper()}")

        valor = ler_valor("Valor: R$ ")

        if tipo == "despesa" and valor > saldo(dados):
            cores.erro("Saldo insuficiente.")
            return

        descricao = cores.entrada("Descrição: ") or "Sem descrição"
        categoria = cores.entrada("Categoria: ") or "Outros"

        if categoria.casefold() == AJUSTE.casefold():
            cores.erro("Categoria reservada para ajustes.")
            return

    else:
        descricao = "Conciliação manual"
        categoria = AJUSTE

    movimento = {
        "tipo": tipo,
        "valor": valor,
        "descricao": descricao,
        "categoria": categoria,
        "data": datetime.now().strftime(DATA)
    }

    salvar(dados, dados["movimentacoes"] + [movimento])


def historico(dados):
    cores.titulo("HISTÓRICO DE MOVIMENTAÇÕES")

    if not dados["movimentacoes"]:
        print("Nenhuma movimentação registrada.")
        return

    for numero, item in enumerate(dados["movimentacoes"], 1):
        categoria = item.get("categoria", "Outros")

        if categoria == AJUSTE:
            cor = cores.CINZA
        elif item["tipo"] == "receita":
            cor = cores.VERDE
        else:
            cor = cores.VERMELHO

        sinal = "+" if item["tipo"] == "receita" else "-"

        print(f"\n{cores.CRIMSON}[{numero}]{cores.RESET} "
              f"{item['descricao']}")

        print(f"{cor}{sinal} {moeda(item['valor'])}{cores.RESET}")
        print(f"{cores.CINZA}{item['data']} | {categoria}{cores.RESET}")

        cores.linha()


def alterar(dados, escolha):
    historico(dados)
    movimentos = dados["movimentacoes"].copy()

    if not movimentos:
        return

    numero = cores.entrada("Número da movimentação (0 para voltar): ")

    if numero == "0":
        return

    if not numero.isascii() or not numero.isdigit() or len(numero) > 9:
        cores.erro("Número inválido.")
        return

    indice = int(numero) - 1

    if not 0 <= indice < len(movimentos):
        cores.erro("Movimentação não encontrada.")
        return

    if escolha == "4":
        item = movimentos[indice].copy()

        if item.get("categoria") == AJUSTE:
            cores.erro("Utilize a opção de ajuste de saldo.")
            return

        cores.titulo("EDITAR MOVIMENTAÇÃO")

        item["valor"] = ler_valor("Novo valor: R$ ")

        descricao = cores.entrada("Nova descrição (Enter para manter): ")
        categoria = cores.entrada("Nova categoria (Enter para manter): ")

        if categoria.casefold() == AJUSTE.casefold():
            cores.erro("Categoria reservada para ajustes.")
            return

        item["descricao"] = descricao or item["descricao"]
        item["categoria"] = categoria or item.get("categoria", "Outros")

        movimentos[indice] = item

    elif escolha == "5":
        resposta = cores.entrada("Confirmar exclusão? (s/n): ")

        if resposta.lower() != "s":
            print("Exclusão cancelada.")
            return

        movimentos.pop(indice)

    salvar(dados, movimentos)


def ajustar(dados):
    cores.titulo("AJUSTE DE SALDO")

    print("Saldo registrado:", moeda(saldo(dados)))

    atual = ler_valor("Saldo correto: R$ ", 0)
    diferenca = atual - saldo(dados)

    if diferenca == 0:
        cores.sucesso("O saldo já está correto.")
        return

    print("Diferença:", moeda(diferenca))

    resposta = cores.entrada("Confirmar ajuste? (s/n): ")

    if resposta.lower() == "s":
        tipo = "receita" if diferenca > 0 else "despesa"
        registrar(dados, tipo, abs(diferenca))


def resumo(dados):
    mes = datetime.now().strftime("%m/%Y")

    receitas = 0
    despesas = 0
    ajustes = 0
    categorias = {}

    for item in dados["movimentacoes"]:
        data = datetime.strptime(item["data"], DATA)

        if data.strftime("%m/%Y") != mes:
            continue

        valor = item["valor"]
        categoria = item.get("categoria", "Outros")

        if categoria == AJUSTE:
            if item["tipo"] == "receita":
                ajustes += valor
            else:
                ajustes -= valor

        elif item["tipo"] == "receita":
            receitas += valor

        else:
            despesas += valor
            categorias[categoria] = categorias.get(categoria, 0) + valor

    cores.titulo(f"RESUMO FINANCEIRO | {mes}")

    print(f"{cores.VERDE}Receitas: {moeda(receitas)}{cores.RESET}")
    print(f"{cores.VERMELHO}Despesas: {moeda(despesas)}{cores.RESET}")

    print(f"Resultado mensal: {moeda(receitas - despesas)}")
    print(f"Ajustes de saldo: {moeda(ajustes)}")
    print(f"Saldo disponível: {moeda(saldo(dados))}")

    if categorias:
        cores.linha()
        print("Despesas por categoria:\n")

        for categoria, valor in categorias.items():
            print(f"{categoria}: {moeda(valor)}")


def executar_carteira():
    try:
        dados = carregar()

        while True:
            cores.titulo("MINHA CARTEIRA")

            print(f"\nSaldo disponível: "
                  f"{cores.VERDE}{moeda(saldo(dados))}{cores.RESET}\n")

            cores.opcao(1, "Registrar receita")
            cores.opcao(2, "Registrar despesa")
            cores.opcao(3, "Histórico de movimentações")
            cores.opcao(4, "Editar movimentação")
            cores.opcao(5, "Excluir movimentação")
            cores.opcao(6, "Ajustar saldo")
            cores.opcao(7, "Resumo financeiro mensal")
            cores.opcao(0, "Voltar")

            cores.linha()

            escolha = cores.entrada("Escolha uma opção: ")

            if escolha == "1":
                registrar(dados, "receita")
            elif escolha == "2":
                registrar(dados, "despesa")
            elif escolha == "3":
                historico(dados)
            elif escolha in ("4", "5"):
                alterar(dados, escolha)
            elif escolha == "6":
                ajustar(dados)
            elif escolha == "7":
                resumo(dados)
            elif escolha == "0":
                break
            else:
                cores.erro("Opção inválida.")

    except (OSError, ValueError, KeyError, TypeError, AttributeError) as erro:
        cores.erro(f"Erro na carteira: {erro}")

    except (KeyboardInterrupt, EOFError):
        print("\nCarteira encerrada.")


if __name__ == "__main__":
    executar_carteira()