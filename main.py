from utilitarios import cadastrar_categoria, cadastrar_transacao, calcular_saldo_total


categoria_receitas = cadastrar_categoria("Receitas")
categoria_contas = cadastrar_categoria("Contas Fixas")
categoria_lazer = cadastrar_categoria("Lazer")
categoria_viagens = cadastrar_categoria("Viagens")

cadastrar_transacao(descricao="Salario de Janeiro", valor=1000.0, categoria=categoria_receitas)
cadastrar_transacao(descricao="Mesada", valor=46.0, categoria=categoria_receitas)
cadastrar_transacao(descricao="Ingresso Show", valor=-80.0, categoria=categoria_lazer)
cadastrar_transacao(descricao="Conta de luz", valor=-100.0, categoria=categoria_contas)
cadastrar_transacao(descricao="Disney", valor=-356.0, categoria=categoria_viagens)

total = calcular_saldo_total()
print(f"Saldo Total: R$ {total}")