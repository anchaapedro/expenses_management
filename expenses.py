from datetime import datetime

conta = {
    "saldo": 0.0,
    "transacoes": []
}

despesas_fixas = {}

while True:
    print("\n=== Sistema Bancário ===")
    print("1 - Depositar dinheiro")
    print("2 - Nova transação")
    print("3 - Ver extrato")
    print("4 - Ver resumo por categoria")
    print("5 - Criar despesas fixas")
    print("6 - Sair")

    escolha = input("Escolha uma opção: ").strip()

    if escolha == "1":
        try:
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

            categoria = input("Categoria: ").lower().strip()

            try:
                valor = float(input("Valor: ").replace(',', '.'))
            except ValueError:
                print("Valor inválido.")
                continue

            if valor <= 0:
                print("O valor deve ser maior que zero.")
                continue

            data = datetime.now().strftime("%Y-%m-%d")

            if tipo == "credito":
                conta["saldo"] += valor
            else:
                if valor > conta["saldo"]:
                    print("Saldo insuficiente.")
                    continue
                conta["saldo"] -= valor

            conta["transacoes"].append({
                "tipo": tipo,
                "categoria": categoria,
                "valor": valor,
                "data": data
            })

            print("Transação registrada com sucesso.")

    elif escolha == "3":
        if not conta["transacoes"]:
            print("Nenhuma transação registrada.")
            continue

        print("\n=== Extrato ===")
        for i, t in enumerate(conta["transacoes"]):
            sinal = "+" if t["tipo"] == "credito" else "-"
            print(f"{i} | {t['data']} | {t['categoria']} | {sinal}Mzn{t['valor']:.2f}")

        print(f"\nSaldo atual: Mzn{conta['saldo']:.2f}")

    elif escolha == "4":
        if not conta["transacoes"]:
            print("Nenhuma transação registrada.")
            continue

        resumo = {}

        for t in conta["transacoes"]:
            if t["tipo"] == "debito":
                categoria = t["categoria"]
                valor = t["valor"]

                if categoria in resumo:
                    resumo[categoria] += valor
                else:           
                    resumo[categoria] = valor

                if not resumo:
                    print("Nenhum gasto encontrado")
                    continue

                print("\n=== Resumo de Gastos por Categoria ===")
                for categoria, valor in resumo.items():
                    print(f"{categoria}: Mzn{valor:.2f}")

        resumo = {}
        for t in conta["transacoes"]:
            cat = t["categoria"]
            if cat not in resumo:
                resumo[cat] = {"credito": 0.0, "debito": 0.0}
            resumo[cat][t["tipo"]] += t["valor"]

        print("\n=== Resumo por Categoria ===")
        for cat, valores in resumo.items():
            print(f"{cat}: +Mzn{valores['credito']:.2f} / -Mzn{valores['debito']:.2f}")


    elif escolha == "5":
        nome = input("Nome da despesa fixa:").lower().strip()
        try:
            valor = float(input("Valor da despesa fixa:").replace(',', '.'))
        except ValueError:
            print("Valor inválido.")
            continue
        despesas_fixas[nome] = valor
        print(f"Despesa fixa '{nome}' de Mzn{valor:.2f} criada com sucesso.")

    elif escolha == "6":
        print("Saindo do sistema...")
        break

    else:
        print("Opção inválida. Tente novamente.")