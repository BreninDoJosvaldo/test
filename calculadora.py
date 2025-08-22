escolha_um_sistema = float(input('escolha um sistema 1 = adição ou 2 = subtração 3 = multiplicação 4 = divisão e para fechar digite 0'))
while escolha_um_sistema != 0:
    if escolha_um_sistema == 2:
        numero1 = float(input('escolha um numero'))
        numero2 = float(input('escolha um numero novamente'))
        resultado2 = numero1 - numero2
        print(f'seu resultado é: {resultado2}')
        fechar = float(input('continuar? 5 sim. 0 não'))
        if fechar == 5:
            resultado2 = float(input("seu resultado anterior"))
            numero3 = float(input('um numero novamente'))
            resultado22 = resultado2 - numero3
            print(f'"seu resultado é" {resultado22}' )
            fechar = float(input('continuar? 5 sim. 6 não'))
            if fechar == 6:
                print(f'obrigado, seu resultado foi {resultado22}')
                escolha_um_sistema = float(input('escolha um sistema 1 = adição ou 2 = subtração 3 = multiplicação 4 = divisão e para fechar digite 0'))
        else:
            print(f'obrigado, seu resultado foi {resultado2}')
            escolha_um_sistema = float(input('escolha um sistema 1 = adição ou 2 = subtração 3 = multiplicação 4 = divisão e para fechar digite 0'))
    if escolha_um_sistema == 1:
        numero1 = float(input('escolha um numero'))
        numero2 = float(input('escolha um numero novamente'))
        resultado2 = numero1 + numero2
        print(f'seu resultado é: {resultado2}')
        fechar = float(input('continuar? 5 sim. 0 não'))
        if fechar == 5:
            resultado2 = float(input("seu resultado anterior"))
            numero3 = float(input('um numero novamente'))
            resultado22 = resultado2 + numero3
            print(f'"seu resultado é" {resultado22}' )
            fechar = float(input('continuar? 5 sim. 6 não'))
            if fechar == 6:
                print(f'obrigado, seu resultado foi {resultado22}')
                escolha_um_sistema = float(input('escolha um sistema 1 = adição ou 2 = subtração 3 = multiplicação 4 = divisão e para fechar digite 0'))
        else:
            print(f'obrigado, seu resultado foi {resultado2}')
            escolha_um_sistema = float(input('escolha um sistema 1 = adição ou 2 = subtração 3 = multiplicação 4 = divisão e para fechar digite 0'))
    if escolha_um_sistema == 3:
        numero1 = float(input('escolha um numero'))
        numero2 = float(input('escolha um numero novamente'))
        resultado2 = numero1 * numero2
        print(f'seu resultado é: {resultado2}')
        fechar = float(input('continuar? 5 sim. 0 não'))
        if fechar == 5:
            resultado2 = float(input("seu resultado anterior"))
            numero3 = float(input('um numero novamente'))
            resultado22 = resultado2 * numero3
            print(f'"seu resultado é" {resultado22}' )
            fechar = float(input('continuar? 5 sim. 6 não'))
            if fechar == 6:
                print(f'obrigado, seu resultado foi {resultado22}')
                escolha_um_sistema = float(input('escolha um sistema 1 = adição ou 2 = subtração 3 = multiplicação 4 = divisão e para fechar digite 0'))
        else:
            print(f'obrigado, seu resultado foi {resultado2}')
            escolha_um_sistema = float(input('escolha um sistema 1 = adição ou 2 = subtração 3 = multiplicação 4 = divisão e para fechar digite 0'))
    if escolha_um_sistema == 4:
        numero1 = float(input('escolha um numero'))
        numero2 = float(input('escolha um numero novamente'))
        resultado2 = numero1 / numero2
        print(f'seu resultado é: {resultado2}')
        fechar = float(input('continuar? 5 sim. 0 não'))
        if fechar == 5:
            resultado2 = float(input("seu resultado anterior"))
            numero3 = float(input('um numero novamente'))
            resultado22 = resultado2 / numero3
            print(f'"seu resultado é" {resultado22}' )
            fechar = float(input('continuar? 5 sim. 6 não'))
            if fechar == 6:
                print(f'obrigado, seu resultado foi {resultado22}')
                escolha_um_sistema = float(input('escolha um sistema 1 = adição ou 2 = subtração 3 = multiplicação 4 = divisão e para fechar digite 0'))
        else:
            print(f'obrigado, seu resultado foi {resultado2}')
            escolha_um_sistema = float(input('escolha um sistema 1 = adição ou 2 = subtração 3 = multiplicação 4 = divisão e para fechar digite 0'))