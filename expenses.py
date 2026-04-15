from datetime import datetime

conta = {
    "saldo": 0.0,
    "transacoes": []
}

despesas_fixas = {}

while True:
    print("SISTEMA BANCARIO")
    print("0 - Ver saldo atual")
    print("1 - Adicionar budget")
    print("2 - Nova transação")
    print("3 - Criar despesa fixa")
    print("4 - Ver extracto")
    print("5 - Ver resumo por categoria")
    print("6 - Sair")

    escolha = input("Escolha uma opção: ").strip()

    if escolha == "0":
        print(f"\nSaldo actual: {conta['saldo']:.2f} Mzn")

    elif escolha == "1":
        print("\nTipo de deposito:")
        print("1 - Salário")
        print("2 - Outro")
        try:
            tipo_deposito = input("Escolha o tipo de depósito: ").strip()
            if tipo_deposito == "1":
                categoria = "salário"
            else:
                categoria = "outro"

            valor = float(input("Valor do depósito: ").replace(',', '.'))
        except ValueError:
            print("Valor inválido.")
            continue

        if valor <= 0:
            print("O valor deve ser maior que zero.")
            continue

        data = datetime.now().strftime("%Y-%m-%d")
        conta["saldo"] += valor
        conta["transacoes"].append({
            "tipo": "credito",
            "categoria": "deposito",
            "valor": valor,
            "data": data
        })
        print(f"Depósito de Mzn{valor:.2f} realizado com sucesso.")

    elif escolha == "2":
        print("\nTipo de transação:")
        print("1 - Crédito")
        print("2 - Débito")

        tipo_input = input("Escolha: ").strip()
        if tipo_input not in ["1", "2"]:
            print("Tipo inválido.")
            continue

        tipo = "credito" if tipo_input == "1" else "debito"

        while True:
            print(f"\n=== Nova transação ({tipo.upper()}) ===")
            print("1 - Adicionar transação")
            print("2 - Voltar ao menu principal")

            sub_escolha = input("Escolha: ").strip()

            if sub_escolha == "2":
                break
            if sub_escolha != "1":
                print("Opção inválida.")
                continue

            if tipo == "debito" and despesas_fixas:
                print("\nDespesas fixas disponíveis:")
                for nome, valor_fix in despesas_fixas.items():
                    print(f"- {nome} (Mzn{valor_fix:.2f})")
                categoria = input("Deseja associar a uma despesa fixa? (digite o nome ou 'nenhuma'): ").lower().strip()
                if categoria in despesas_fixas:
                    valor = despesas_fixas[categoria]
                else:
                    categoria = input("Digite a categoria da transação: ").lower().strip()
                    try:
                        valor = float(input("Valor da transação: ").replace(',', '.'))
                    except ValueError:
                        print("Valor inválido.")
                        continue
            else:
                categoria = input("Digite a categoria da transação: ").lower().strip()
                try:
                    valor = float(input("Valor da transação: ").replace(',', '.'))
                except ValueError:
                    print("Valor inválido.")
                    continue

            if valor <= 0:
                print("O valor deve ser maior que zero.")
                continue

            if tipo == "debito" and valor > conta["saldo"]:
                print("Saldo insuficiente.")
                continue

            data = datetime.now().strftime("%Y-%m-%d")
            conta["saldo"] += valor if tipo == "credito" else -valor

            conta["transacoes"].append({
                "tipo": tipo,
                "categoria": categoria,
                "valor": valor,
                "data": data
            })

            print(f"Transação de Mzn{valor:.2f} registrada com sucesso na categoria '{categoria}'.")

    elif escolha == "3":
        nome = input("Nome da despesa fixa: ").lower().strip()
        try:
            valor = float(input("Valor fixo: ").replace(',', '.'))
        except ValueError:
            print("Valor inválido.")
            continue
        despesas_fixas[nome] = valor
        print(f"Despesa fixa '{nome}' registrada com valor Mzn{valor:.2f}.")

    elif escolha == "4":
        if not conta["transacoes"]:
            print("Nenhuma transação registrada.")
            continue
        print("\n=== Extrato ===")
        for i, t in enumerate(conta["transacoes"]):
            sinal = "+" if t["tipo"] == "credito" else "-"
            print(f"{i} | {t['data']} | {t['categoria']} | {sinal}Mzn{t['valor']:.2f}")
        print(f"\nSaldo atual: Mzn{conta['saldo']:.2f}")

    elif escolha == "5":
        if not conta["transacoes"]:
            print("Nenhuma transação registrada.")
            continue
        resumo = {}
        for t in conta["transacoes"]:
            if t["tipo"] == "debito":
                cat = t["categoria"]
                resumo[cat] = resumo.get(cat, 0) + t["valor"]
        if not resumo:
            print("Nenhum gasto encontrado.")
            continue
        print("\n=== Resumo por Categoria ===")
        for cat, total in resumo.items():
            print(f"{cat.capitalize()}: Mzn{total:.2f}")

    elif escolha == "6":
        print("Saindo do sistema...")
        break
    else:
        print("Opção inválida. Tente novamente.")