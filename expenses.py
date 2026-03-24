despesas = {}

while True:
    print("\n=== Calculadora de Despesas ===")
    print("1 - Adicionar despesa")
    print("2 - Ver resumo")
    print("3 - Apagar despesa")
    print("4 - Sair")
    
    escolha = input("Escolha uma opção: ").strip()

    if escolha == "1":
        if despesas:
            print("\nCategorias existentes:")
            for i, cat in enumerate(despesas.keys()):
                print(f"{i} - {cat}")
            print(f"{len(despesas)} - Criar nova categoria")
            
            try:
                opcao = int(input("Escolha uma categoria pelo número: "))
                if opcao == len(despesas):
                    categoria = input("Digite o nome da nova categoria: ").lower().strip()
                elif 0 <= opcao < len(despesas):
                    categoria = list(despesas.keys())[opcao]
                else:
                    print("Opção inválida. Voltando ao menu principal.")
                    continue
            except ValueError:
                print("Entrada inválida. Voltando ao menu principal.")
                continue
        else:
            categoria = input("Digite a categoria da despesa: ").lower().strip()
        try:
            valor = float(input("Digite o valor da despesa: ").replace(',', '.'))
        except ValueError:
            print("Valor inválido. Digite um númeroo.")
            continue
        
        if categoria in despesas:
            despesas[categoria].append(valor)
        else:
            despesas[categoria] = [valor]
        
        print(f"Despesa de Mzn{valor:.2f} adicionada na categoria '{categoria}'.")

    elif escolha == "2":
        if not despesas:
            print("Nenhuma despesa registrada.")
            continue
        
        total = sum([sum(valores) for valores in despesas.values()])
        
        print("\n=== Resumo das Despesas ===")
        print(f"Total gasto: Mzn{total:.2f}")
        
        for categoria, valores in despesas.items():
            subtotal = sum(valores)
            percentual = (subtotal / total) * 100 if total > 0 else 0
            print(f"{categoria.capitalize()}: Mzn{subtotal:.2f} ({percentual:.1f}%)")
            print("Transacoes")
            for i, valor in enumerate(valores):
                print(f" {i} - Mzn{valor:.2f}")
    elif escolha == "3":
        if not despesas:
            print("Nenhuma despesa encontrada.")
            continue

        print("\nCategorias disponíveis:")
        for cat in despesas:
            print(f"- {cat}")

        categoria = input("Digite a categoria: ").lower().strip()

        if categoria not in despesas:
            print("Categoria não encontrada.")
            continue

        valores = despesas[categoria]

        if not valores:
            print("Não há despesas nessa categoria.")
            continue

        print("\nDespesas:")
        for i, valor in enumerate(valores):
            print(f"{i} - Mzn{valor:.2f}")

        try:
            indice = int(input("Escolha o número da despesa para remover: "))
            removido = valores.pop(indice)
            print(f"Despesa de Mzn{removido:.2f} removida.")

            if not valores:
                del despesas[categoria]

        except (ValueError, IndexError):
            print("Índice inválido.")

    elif escolha == "4":
        print("Saindo do programa...")
        break
    else:
        print("Opção inválida, tente novamente.")