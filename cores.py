CRIMSON = "\033[38;2;210;45;55m"
BRANCO = "\033[38;2;220;225;230m"
CINZA = "\033[38;2;145;150;160m"
VERDE = "\033[38;2;74;153;124m"
VERMELHO = "\033[38;2;255;100;100m"

NEGRITO = "\033[1m"
RESET = "\033[0m"


def titulo(texto):
    print(f"\n{CRIMSON}{'=' * 50}{RESET}")
    print(f"{NEGRITO}{CRIMSON}{texto.center(50)}{RESET}")
    print(f"{CRIMSON}{'=' * 50}{RESET}")


def opcao(numero, texto):
    print(f"{CRIMSON}[{numero}]{RESET} {BRANCO}{texto}{RESET}")


def sucesso(texto):
    print(f"{VERDE}{texto}{RESET}")


def erro(texto):
    print(f"{VERMELHO}{texto}{RESET}")


def entrada(texto):
    return input(f"{CRIMSON}{texto}{RESET}").strip()


def linha():
    print(f"{CRIMSON}{'-' * 50}{RESET}")