import cores
from datetime import date
from pathlib import Path
from armazenamento import carregar_json, salvar_json


ARQUIVO = Path(__file__).with_name("dados_treinos.json")

DIAS = (
    "Segunda-feira", "Terça-feira", "Quarta-feira",
    "Quinta-feira", "Sexta-feira", "Sábado", "Domingo"
)

STATUS = ("Concluído", "Parcial", "Descanso")


def carregar():
    if ARQUIVO.exists():
        dados = carregar_json(ARQUIVO)

        if not isinstance(dados["rotina"], list):
            raise ValueError("Rotina inválida.")

        if len(dados["rotina"]) != 7:
            raise ValueError("A rotina deve possuir sete dias.")

        if not isinstance(dados["registros"], list):
            raise ValueError("Histórico inválido.")

        return dados

    dados = {
        "rotina": ["Não definido"] * 7,
        "registros": []
    }

    salvar_json(ARQUIVO, dados)
    return dados


def cor_status(estado):
    if estado == "Concluído":
        return cores.VERDE
    elif estado == "Parcial":
        return cores.BRANCO
    else:
        return cores.CINZA


def mostrar_rotina(dados):
    cores.titulo("ROTINA SEMANAL")

    for numero, dia in enumerate(DIAS):
        print()
        cores.opcao(numero + 1, dia)

        treino = dados["rotina"][numero]

        for atividade in treino.split(" | "):
            print(f"{cores.CINZA}  {atividade}{cores.RESET}")

    cores.linha()


def editar_rotina(dados):
    mostrar_rotina(dados)

    escolha = cores.entrada("Escolha o dia (0 para voltar): ")

    if escolha == "0":
        return

    if escolha not in ("1", "2", "3", "4", "5", "6", "7"):
        cores.erro("Dia inválido.")
        return

    indice = int(escolha) - 1

    print(f"\nTreino atual: {dados['rotina'][indice]}")

    treino = cores.entrada("Novo treino: ")

    if treino:
        dados["rotina"][indice] = treino
        salvar_json(ARQUIVO, dados)
        cores.sucesso("Rotina atualizada.")


def treino_hoje(dados):
    hoje = date.today()
    dia = hoje.weekday()

    print(f"\n{cores.CINZA}{DIAS[dia]} - "
          f"{hoje:%d/%m/%Y}{cores.RESET}")

    print(f"\n{cores.CRIMSON}Treino de hoje:{cores.RESET}")

    for atividade in dados["rotina"][dia].split(" | "):
        print(f"{cores.BRANCO}  {atividade}{cores.RESET}")

    for item in dados["registros"]:
        if item["data"] == hoje.isoformat():
            cor = cor_status(item["status"])

            print(f"\nStatus: {cor}{item['status']}{cores.RESET}")
            print(f"Atividade: {item['atividade']}")
            break


def registrar(dados):
    cores.titulo("REGISTRAR TREINO")
    treino_hoje(dados)

    print()
    cores.opcao(1, "Treino concluído")
    cores.opcao(2, "Treino parcial")
    cores.opcao(3, "Descanso")
    cores.opcao(0, "Voltar")

    escolha = cores.entrada("\nEscolha uma opção: ")

    if escolha == "0":
        return

    if escolha not in ("1", "2", "3"):
        cores.erro("Opção inválida.")
        return

    hoje = date.today()
    indice = None

    for numero, item in enumerate(dados["registros"]):
        if item["data"] == hoje.isoformat():
            indice = numero
            break

    if indice is not None:
        resposta = cores.entrada("Atualizar registro de hoje? (s/n): ")

        if resposta.lower() != "s":
            return

    estado = STATUS[int(escolha) - 1]

    if estado == "Descanso":
        atividade = "Descanso"
    else:
        atividade = cores.entrada("Atividade realizada (Enter para manter a prevista): ")

        if not atividade:
            atividade = dados["rotina"][hoje.weekday()]

        if atividade == "Não definido":
            cores.erro("Informe uma atividade.")
            return

    observacao = cores.entrada("Observação (opcional): ")

    registro = {
        "data": hoje.isoformat(),
        "atividade": atividade,
        "status": estado,
        "observacao": observacao
    }

    if indice is None:
        dados["registros"].append(registro)
    else:
        dados["registros"][indice] = registro

    salvar_json(ARQUIVO, dados)
    cores.sucesso("Treino registrado com sucesso.")


def historico(dados):
    cores.titulo("HISTÓRICO DE TREINOS")

    if not dados["registros"]:
        print("Nenhum treino registrado.")
        return

    for item in reversed(dados["registros"]):
        dia = date.fromisoformat(item["data"])
        cor = cor_status(item["status"])

        print(f"\n{cores.CRIMSON}{dia:%d/%m/%Y}{cores.RESET}")
        print(f"Atividade: {item['atividade']}")
        print(f"Status: {cor}{item['status']}{cores.RESET}")

        if item["observacao"]:
            print(f"{cores.CINZA}Observação: "
                  f"{item['observacao']}{cores.RESET}")

        cores.linha()


def resumo(dados):
    semana = date.today().isocalendar()[:2]

    concluidos = 0
    parciais = 0
    descansos = 0

    for item in dados["registros"]:
        dia = date.fromisoformat(item["data"])

        if dia.isocalendar()[:2] != semana:
            continue

        if item["status"] == "Concluído":
            concluidos += 1
        elif item["status"] == "Parcial":
            parciais += 1
        elif item["status"] == "Descanso":
            descansos += 1

    total = concluidos + parciais + descansos

    cores.titulo("RESUMO SEMANAL")

    print(f"{cores.VERDE}Treinos concluídos: "
          f"{concluidos}{cores.RESET}")

    print(f"{cores.BRANCO}Treinos parciais: "
          f"{parciais}{cores.RESET}")

    print(f"{cores.CINZA}Dias de descanso: "
          f"{descansos}{cores.RESET}")

    cores.linha()

    print(f"Dias com atividade: {concluidos + parciais}")
    print(f"Dias registrados: {total}/7")

    barra = "■" * total + "□" * (7 - total)

    print(f"\n{cores.CRIMSON}{barra}{cores.RESET}")


def executar_treinos():
    try:
        dados = carregar()

        while True:
            cores.titulo("MEUS TREINOS")

            treino_hoje(dados)

            print()
            cores.opcao(1, "Rotina semanal")
            cores.opcao(2, "Editar rotina")
            cores.opcao(3, "Registrar treino")
            cores.opcao(4, "Histórico de treinos")
            cores.opcao(5, "Resumo semanal")
            cores.opcao(0, "Voltar")

            cores.linha()

            escolha = cores.entrada("Escolha uma opção: ")

            if escolha == "1":
                mostrar_rotina(dados)
            elif escolha == "2":
                editar_rotina(dados)
            elif escolha == "3":
                registrar(dados)
            elif escolha == "4":
                historico(dados)
            elif escolha == "5":
                resumo(dados)
            elif escolha == "0":
                break
            else:
                cores.erro("Opção inválida.")

    except (OSError, ValueError, KeyError, TypeError, AttributeError) as erro:
        cores.erro(f"Erro nos treinos: {erro}")

    except (KeyboardInterrupt, EOFError):
        print("\nTreinos encerrados.")


if __name__ == "__main__":
    executar_treinos()