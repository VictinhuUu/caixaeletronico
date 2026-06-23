# ============================================================
#  CAIXA ELETRÔNICO BANCÁRIO - Simulação em Terminal
#  Descrição: Sistema completo de ATM com saldo, depósito,
#             saque e encerramento, totalmente em Python puro.
# ============================================================

# ------------------------------------
# CONFIGURAÇÃO INICIAL DA CONTA
# ------------------------------------
# Saldo inicial fictício da conta (pode ser alterado)
SALDO_INICIAL = 1_500.00

# Nome fictício do titular (personalizável)
TITULAR = "Cliente"


# ============================================================
# FUNÇÕES AUXILIARES
# ============================================================

def formatar_valor(valor: float) -> str:
    """Formata um número float como moeda brasileira (R$ 1.234,56)."""
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def separador(caractere: str = "=", tamanho: int = 40) -> str:
    """Retorna uma linha separadora para o layout do terminal."""
    return caractere * tamanho


def ler_valor(mensagem: str) -> float | None:
    """
    Lê um valor monetário digitado pelo usuário.
    Retorna o float se válido, ou None em caso de erro.
    """
    entrada = input(mensagem).strip().replace(",", ".")
    try:
        valor = float(entrada)
        return valor
    except ValueError:
        print("\n  ⚠  Valor inválido! Digite apenas números (ex: 150.00 ou 150,00).")
        return None


# ============================================================
# OPERAÇÕES DO CAIXA ELETRÔNICO
# ============================================================

def exibir_cabecalho():
    """Exibe o cabeçalho do sistema."""
    print()
    print(separador("="))
    print("       💳  CAIXA ELETRÔNICO BANCÁRIO")
    print(separador("="))
    print(f"  Bem-vindo, {TITULAR}!")
    print(separador("-"))


def consultar_saldo(saldo: float) -> None:
    """
    Exibe o saldo atual da conta.
    Recebe o saldo como parâmetro (sem modificá-lo).
    """
    print()
    print(separador("-"))
    print("  📊  CONSULTA DE SALDO")
    print(separador("-"))
    print(f"  Saldo disponível: {formatar_valor(saldo)}")
    print(separador("-"))


def deposito(saldo: float) -> float:
    """
    Realiza um depósito na conta.
    - Valida se o valor é positivo.
    - Atualiza e retorna o novo saldo.
    """
    print()
    print(separador("-"))
    print("  💰  REALIZAR DEPÓSITO")
    print(separador("-"))

    valor = ler_valor("  Informe o valor a depositar: R$ ")

    # Validação: valor deve existir e ser maior que zero
    if valor is None:
        return saldo  # retorna saldo inalterado em caso de erro de digitação

    if valor <= 0:
        print("\n  ⚠  O valor do depósito deve ser positivo.")
        return saldo

    # Efetua o depósito
    novo_saldo = saldo + valor
    print()
    print(f"  ✅  Depósito de {formatar_valor(valor)} realizado com sucesso!")
    print(f"  Novo saldo: {formatar_valor(novo_saldo)}")
    print(separador("-"))

    return novo_saldo


def saque(saldo: float) -> float:
    """
    Efetua um saque da conta.
    - Valida se o valor é positivo.
    - Verifica se há saldo suficiente.
    - Atualiza e retorna o novo saldo.
    """
    print()
    print(separador("-"))
    print("  💸  EFETUAR SAQUE")
    print(separador("-"))
    print(f"  Saldo disponível: {formatar_valor(saldo)}")
    print()

    valor = ler_valor("  Informe o valor a sacar: R$ ")

    # Validação: valor deve existir e ser positivo
    if valor is None:
        return saldo

    if valor <= 0:
        print("\n  ⚠  O valor do saque deve ser positivo.")
        return saldo

    # Verificação de saldo suficiente
    if valor > saldo:
        print()
        print("  ❌  Saldo insuficiente para realizar o saque.")
        print(f"     Saldo atual:     {formatar_valor(saldo)}")
        print(f"     Valor solicitado: {formatar_valor(valor)}")
        print(separador("-"))
        return saldo

    # Efetua o saque
    novo_saldo = saldo - valor
    print()
    print(f"  ✅  Saque de {formatar_valor(valor)} realizado com sucesso!")
    print(f"  Retire seu dinheiro.")
    print(f"  Novo saldo: {formatar_valor(novo_saldo)}")
    print(separador("-"))

    return novo_saldo


def encerrar():
    """Exibe a mensagem de encerramento e finaliza o programa."""
    print()
    print(separador("="))
    print("  Obrigado por utilizar nosso Caixa Eletrônico.")
    print("  Até logo! 👋")
    print(separador("="))
    print()


# ============================================================
# EXIBIÇÃO DO MENU PRINCIPAL
# ============================================================

def exibir_menu() -> None:
    """Exibe as opções disponíveis no menu interativo."""
    print()
    print("  Escolha uma opção:")
    print()
    print("  [1] 📊  Consultar Saldo")
    print("  [2] 💰  Realizar Depósito")
    print("  [3] 💸  Efetuar Saque")
    print("  [4] 🚪  Encerrar Sistema")
    print()


def ler_opcao() -> str:
    """Lê a opção digitada pelo usuário e retorna como string."""
    return input("  > Opção: ").strip()


# ============================================================
# FUNÇÃO PRINCIPAL — LOOP DO CAIXA ELETRÔNICO
# ============================================================

def main():
    """
    Ponto de entrada do programa.
    Controla o loop principal do caixa eletrônico usando
    uma estrutura while que só encerra quando o usuário
    escolher a opção 4 (Encerrar Sistema).
    """
    saldo = SALDO_INICIAL  # inicializa o saldo da sessão

    exibir_cabecalho()

    # Loop principal — continua até o usuário escolher sair
    while True:
        exibir_menu()
        opcao = ler_opcao()

        if opcao == "1":
            # ── Consultar Saldo
            consultar_saldo(saldo)

        elif opcao == "2":
            # ── Realizar Depósito (retorna saldo atualizado)
            saldo = deposito(saldo)

        elif opcao == "3":
            # ── Efetuar Saque (retorna saldo atualizado)
            saldo = saque(saldo)

        elif opcao == "4":
            # ── Encerrar o sistema
            encerrar()
            break  # sai do loop e finaliza o programa

        else:
            # ── Opção inválida
            print()
            print("  ⚠  Opção inválida! Digite um número entre 1 e 4.")


# ============================================================
# PONTO DE ENTRADA DO SCRIPT
# ============================================================
if __name__ == "__main__":
    main()