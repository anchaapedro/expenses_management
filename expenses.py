from datetime import datetime

conta = {
    "saldo": 0.0,
    "transacoes": []
}

while True:
    print("\n=== Sistema Bancário ===")
    print("1 - Nova transação")
    print("2 - Ver extrato")
    print("3 - Ver resumo mensal")
    print("4 - Sair")

    escolha = input("Escolha uma opção: ").strip()

    if escolha == "1":
        print("\nTipo de transação:")
        print("1 - Crédito")
        print("2 - Débito")

        tipo_input = input("Escolha: ").strip()

        if tipo_input not in ["1", "2"]:
            print("Tipo inválido.")
            continue

        categoria = input("Categoria: ").lower().strip()

        try:
            valor = float(input("Valor: ").replace(',', '.'))
        except ValueError:
            print("Valor inválido.")
            continue

        data = datetime.now().strftime("%Y-%m-%d")

        if tipo_input == "1":
            conta["saldo"] += valor
            tipo = "credito"
        else:
            if valor > conta["saldo"]:
                print("Saldo insuficiente.")
                continue
            conta["saldo"] -= valor
            tipo = "debito"

        conta["transacoes"].append({
            "tipo": tipo,
            "categoria": categoria,
            "valor": valor,
            "data": data
        })

        print(f"Transação registrada com sucesso.")

    elif escolha == "2":
        if not conta["transacoes"]:
            print("Nenhuma transação registrada.")
            continue

        print("\n=== Extrato ===")
        for i, t in enumerate(conta["transacoes"]):
            sinal = "+" if t["tipo"] == "credito" else "-"
            print(f"{i} | {t['data']} | {t['categoria']} | {sinal}Mzn{t['valor']:.2f}")

        print(f"\nSaldo atual: Mzn{conta['saldo']:.2f}")

    elif escolha == "3":
        mes = input("Digite o mês (YYYY-MM): ")

        total_gastos = 0

        for t in conta["transacoes"]:
            if t["tipo"] == "debito" and t["data"].startswith(mes):
                total_gastos += t["valor"]

        print(f"Gasto total no mês: Mzn{total_gastos:.2f}")

    elif escolha == "4":
        print("Saindo...")
        break

    else:
        print("Opção inválida.")