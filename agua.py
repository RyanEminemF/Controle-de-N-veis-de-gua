from colorama import Fore, Style, init

init()

niveis = [
    "Nível 1 - Muito baixo (crítico)",
    "Nível 2 - Baixo",
    "Nível 3 - Médio",
    "Nível 4 - Alto",
    "Nível 5 - Muito alto (alerta)"
]

def cor_do_nivel(nivel):
    if nivel == 1:
        return Fore.RED
    elif nivel == 2:
        return Fore.YELLOW
    elif nivel == 3:
        return Fore.GREEN
    elif nivel == 4:
        return Fore.CYAN
    elif nivel == 5:
        return Fore.BLUE
    else:
        return Fore.WHITE
    
print('=====================================================')

nivel_escolhido = int(input("Digite o nível do reservatório (1 a 5): "))

print('=====================================================')

if 1 <= nivel_escolhido <= 5:
    cor = cor_do_nivel(nivel_escolhido)
    print(cor + niveis[nivel_escolhido - 1])
else:
    print(Fore.WHITE + "Nível inválido! Digite um número de 1 a 5.")

print(Style.RESET_ALL)