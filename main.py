import cores
from carteira import executar_carteira
from treinos import executar_treinos


def main():
    while True:
        cores.titulo("LIMIT BREAKER")

        print(f"{cores.CINZA}"
              f"{'Supere quem você era ontem.'.center(50)}"
              f"{cores.RESET}\n")

        cores.opcao(1, "Minha Carteira")
        cores.opcao(2, "Meus Treinos")
        cores.opcao(0, "Sair")

        cores.linha()

        escolha = cores.entrada("Escolha uma opção: ")

        if escolha == "1":
            executar_carteira()

        elif escolha == "2":
            executar_treinos()

        elif escolha == "0":
            print("\nAté a próxima!")
            break

        else:
            cores.erro("Opção inválida.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nPrograma encerrado.")