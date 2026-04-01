from datetime import datetime

conta = {
    "saldo": 0.0,
    "transacoes": []
}

while True:
    print("\n=== Sistema Bancário ===")
    print("1 - Depositar dinheiro")
    print("2 - Nova transação")
    print("3 - Ver extrato")
    print("4 - Ver resumo mensal")
    print("5 - Sair")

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
        print("1 - Crédito (entrada)")
        print("2 - Débito (saída)")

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

        mes = input("Digite o mês (YYYY-MM): ").strip()

        total_gastos = 0
        total_entradas = 0

        for t in conta["transacoes"]:
            if t["data"].startswith(mes):
                if t["tipo"] == "debito":
                    total_gastos += t["valor"]
                else:
                    total_entradas += t["valor"]

        print(f"\nResumo do mês {mes}:")
        print(f"Total de entradas: Mzn{total_entradas:.2f}")
        print(f"Total de saídas: Mzn{total_gastos:.2f}")
        print(f"Saldo no mês: Mzn{total_entradas - total_gastos:.2f}")

    elif escolha == "5":
        print("Saindo do sistema...")
        break

    else:
        print("Opção inválida. Tente novamente.")