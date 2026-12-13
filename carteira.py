
import json
import re
from datetime import datetime
from decimal import Decimal
from pathlib import Path

ARQUIVO = Path(__file__).with_name("dados_carteira.json")
SINAIS = {"receita": 1, "despesa": -1}

def moeda(valor):
    return f"R$ {Decimal(valor) / 100:.2f}".replace(".", ",")

def ler_valor(mensagem, minimo=1):
    while True:
        texto = input(mensagem).strip().replace(",", ".")
        if re.fullmatch(r"[0-9]{1,9}(\.[0-9]{1,2})?", texto):
            valor = int(Decimal(texto) * 100)
            if valor >= minimo:
                return valor
        print("Digite um valor válido.")

def salvar(dados):
    temp = ARQUIVO.with_suffix(".tmp")
    temp.write_text(json.dumps(dados, indent=4, ensure_ascii=False), encoding="utf-8")
    temp.replace(ARQUIVO)

def saldo(dados):
    total = dados["saldo_inicial"]
    for item in dados["movimentacoes"]:
        total += SINAIS[item["tipo"]] * item["valor"]
    return total

def registrar(dados, tipo):
    valor = ler_valor(f"Valor da {tipo}: R$ ")
    if tipo == "despesa" and valor > saldo(dados):
        print("Saldo insuficiente.")
        return
    descricao = input("Descrição: ").strip() or "Sem descrição"
    data = datetime.now().strftime("%d/%m/%Y %H:%M")
    dados["movimentacoes"].append({"tipo": tipo, "valor": valor,
                                  "descricao": descricao, "data": data})
    salvar(dados)
    print("Movimentação registrada!")

def executar_carteira():
    try:
        if ARQUIVO.exists():
            dados = json.loads(ARQUIVO.read_text(encoding="utf-8"))
        else:
            inicial = ler_valor("Saldo inicial: R$ ", 0)
            dados = {"saldo_inicial": inicial, "movimentacoes": []}
            salvar(dados)
        while True:
            print(f"\n--- LIMIT BREAKER | MINHA CARTEIRA ---\nSaldo: {moeda(saldo(dados))}")
            print("[1] Receita\n[2] Despesa\n[3] Histórico\n[0] Sair")
            opcao = input("Escolha: ").strip()
            if opcao in ("1", "2"):
                tipo = "receita" if opcao == "1" else "despesa"
                registrar(dados, tipo)
            elif opcao == "3":
                if not dados["movimentacoes"]:
                    print("Nenhuma movimentação.")
                for item in dados["movimentacoes"]:
                    print(item["data"], item["tipo"], moeda(item["valor"]),
                          item["descricao"], sep=" | ")
            elif opcao == "0":
                break
            else:
                print("Opção inválida.")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as erro:
        print(f"Erro na carteira: {erro}")
    except (KeyboardInterrupt, EOFError):
        print("\nCarteira encerrada.")

if __name__ == "__main__":
    executar_carteira()
