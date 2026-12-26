from datetime import datetime
from pathlib import Path

import cores
import planejamento
from armazenamento import carregar_json, salvar_json
from planejamento import confirmar, dinheiro as moeda, entrada, ler_valor

ARQUIVO = Path(__file__).with_name("dados_carteira.json")
DATA = "%d/%m/%Y %H:%M"
AJUSTE = "Ajuste de saldo"
SINAL = {"receita": 1, "despesa": -1}

OPCOES = (
    "Registrar receita",
    "Registrar despesa",
    "Histórico de movimentações",
    "Editar movimentação",
    "Excluir movimentação",
    "Ajustar saldo",
    "Resumo financeiro mensal",
    "Planejamento financeiro"
)


def carregar():
    if not ARQUIVO.exists():
        inicial = ler_valor("Saldo inicial", 0)

        salvar_json(ARQUIVO, {
            "saldo_inicial": inicial,
            "movimentacoes": []
        })

    dados = carregar_json(ARQUIVO)

    if type(dados["saldo_inicial"]) is not int:
        raise ValueError("Saldo inicial inválido.")

    if not isinstance(dados["movimentacoes"], list):
        raise ValueError("Histórico inválido.")

    for item in dados["movimentacoes"]:
        if item["tipo"] not in SINAL or type(item["valor"]) is not int or item["valor"] <= 0:
            raise ValueError("Movimentação inválida.")

        datetime.strptime(item["data"], DATA)

    return dados


def saldo(dados):
    total = dados["saldo_inicial"]

    for item in dados["movimentacoes"]:
        total += SINAL[item["tipo"]] * item["valor"]

    return total


def salvar(dados, movimentos, mensagem):
    novo = dados.copy()
    novo["movimentacoes"] = movimentos

    if saldo(novo) < 0:
        cores.erro("Essa alteração deixaria o saldo negativo.")
        return

    salvar_json(ARQUIVO, novo)
    dados.update(novo)

    cores.sucesso(mensagem)


def historico(dados):
    cores.titulo("HISTÓRICO DE MOVIMENTAÇÕES")

    if not dados["movimentacoes"]:
        print("Nenhuma movimentação registrada.")

    for numero, item in enumerate(dados["movimentacoes"], 1):
        categoria = item.get("categoria", "Outros")
        sinal = "+" if item["tipo"] == "receita" else "-"
        cor = cores.VERDE if sinal == "+" else cores.VERMELHO

        if categoria == AJUSTE:
            cor = cores.CINZA

        print(f"{cores.CRIMSON}[{numero}]{cores.RESET} {item['descricao']}")
        print(f"{cor}{sinal} {moeda(item['valor'])}{cores.RESET}")
        print(f"{cores.CINZA}{item['data']} | {categoria}{cores.RESET}")

        cores.linha()


def movimentar(dados, escolha):
    movimentos = dados["movimentacoes"].copy()
    aviso = ""

    if escolha in ("1", "2"):
        tipo = "receita" if escolha == "1" else "despesa"

        item = {
            "tipo": tipo,
            "data": datetime.now().strftime(DATA)
        }

        movimentos.append(item)

    else:
        historico(dados)

        if not movimentos:
            return

        texto = entrada("Número da movimentação (0 para voltar): ")

        if texto == "0":
            return

        indice = int(texto) - 1 if texto.isdecimal() and len(texto) <= 9 else -1

        if not 0 <= indice < len(movimentos):
            raise ValueError("Movimentação não encontrada.")

        item = movimentos[indice].copy()
        resumo_item = f"{item['descricao']} | {moeda(item['valor'])}"

        if escolha == "5":
            confirmar(f"Excluir {resumo_item}?")

            movimentos.pop(indice)

            salvar(dados, movimentos, f"Exclusão concluída: {resumo_item}")
            return

        if item.get("categoria") == AJUSTE:
            raise ValueError("Use a opção Ajustar saldo.")

        print("Editando:", resumo_item)

        movimentos[indice] = item
        aviso = " (Enter para manter)"

    item["valor"] = ler_valor("Valor", manter=item.get("valor"))

    if escolha == "2" and item["valor"] > saldo(dados):
        raise ValueError("Saldo insuficiente para esse valor.")

    descricao = entrada(f"Descrição{aviso}: ")
    categoria = entrada(f"Categoria{aviso}: ")

    while planejamento.chave(categoria) == planejamento.chave(AJUSTE):
        cores.erro("Categoria reservada para ajustes.")
        categoria = entrada(f"Categoria{aviso}: ")

    item["descricao"] = descricao or item.get("descricao", "Sem descrição")
    item["categoria"] = categoria or item.get("categoria", "Outros")

    acao = "atualizada" if escolha == "4" else "registrada"

    salvar(
        dados,
        movimentos,
        f"{item['tipo'].capitalize()} {acao}: {moeda(item['valor'])}"
    )


def ajustar(dados):
    cores.titulo("AJUSTAR SALDO")

    atual = saldo(dados)

    print("Saldo registrado:", moeda(atual))

    diferenca = ler_valor("Saldo correto", 0) - atual

    if diferenca == 0:
        cores.sucesso("O saldo já está correto.")
        return

    print("Diferença:", moeda(diferenca))

    confirmar("Confirmar ajuste?")

    item = {
        "tipo": "receita" if diferenca > 0 else "despesa",
        "valor": abs(diferenca),
        "categoria": AJUSTE,
        "descricao": "Conciliação manual",
        "data": datetime.now().strftime(DATA)
    }

    mensagem = f"Saldo ajustado para {moeda(atual + diferenca)}."

    salvar(dados, dados["movimentacoes"] + [item], mensagem)


def resumo(dados):
    mes = datetime.now().strftime("%m/%Y")

    receitas = ajustes = 0
    categorias = {}

    for item in dados["movimentacoes"]:
        if datetime.strptime(item["data"], DATA).strftime("%m/%Y") != mes:
            continue

        valor = item["valor"]
        categoria = item.get("categoria", "Outros")

        if categoria == AJUSTE:
            ajustes += SINAL[item["tipo"]] * valor

        elif item["tipo"] == "receita":
            receitas += valor

        else:
            categoria = " ".join(categoria.split()).casefold()
            categorias[categoria] = categorias.get(categoria, 0) + valor

    despesas = sum(categorias.values())

    cores.titulo(f"RESUMO FINANCEIRO | {mes}")

    print(f"{cores.VERDE}Receitas: {moeda(receitas)}{cores.RESET}")
    print(f"{cores.VERMELHO}Despesas: {moeda(despesas)}{cores.RESET}")

    print("Resultado mensal:", moeda(receitas - despesas))
    print("Ajustes de saldo:", moeda(ajustes))
    print("Saldo disponível:", moeda(saldo(dados)))

    for categoria, valor in categorias.items():
        print(f"  {categoria.capitalize()}: {moeda(valor)}")


def executar_carteira():
    try:
        dados = carregar()

        while True:
            cores.titulo("MINHA CARTEIRA")

            print(f"Saldo disponível: {cores.VERDE}{moeda(saldo(dados))}{cores.RESET}")

            for numero, texto in enumerate(OPCOES, 1):
                cores.opcao(numero, texto)

            cores.opcao(0, "Voltar")
            cores.linha()

            print("Use /voltar para cancelar uma operação.")

            try:
                escolha = entrada("Escolha uma opção: ")

                if escolha == "0":
                    break

                elif escolha in ("1", "2", "4", "5"):
                    cores.titulo(OPCOES[int(escolha) - 1].upper())
                    movimentar(dados, escolha)

                elif escolha == "3":
                    historico(dados)

                elif escolha == "6":
                    ajustar(dados)

                elif escolha == "7":
                    resumo(dados)

                elif escolha == "8":
                    consulta = dados.copy()
                    consulta["saldo_atual"] = saldo(dados)

                    planejamento.executar("financeiro", consulta)

                else:
                    cores.erro("Opção inválida.")

            except (ValueError, OSError) as erro:
                cores.erro(str(erro))

    except (OSError, ValueError, KeyError, TypeError, AttributeError) as erro:
        cores.erro(f"Erro na carteira: {erro}")

    except (KeyboardInterrupt, EOFError):
        print("Carteira encerrada.")


if __name__ == "__main__":
    executar_carteira()