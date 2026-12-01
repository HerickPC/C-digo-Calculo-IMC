#Projeto Imc
#Autor Herick

senha = input ("Digite a senha: ")
if senha == 'batata':

    nome = input ("Digite Seu nome: ")
    peso = float (input ("Digite seu peso: "))
    altura = float (input ("Digite sua altura: "))
    imc = peso / (altura*altura)
    print ( "Seu IMC é:", imc)
    print (f'Seu peso é: {peso:.2f} e seu IMC é: {imc:.2f}')
    if imc < 18.5:
        print ("Você está abaixo do peso")
    elif imc <= 24.9:
        print ("Peso normal")
    elif imc <= 29.9:
        print ("Sobrepeso")
    elif imc <= 34.9:
        print ("Obesidade 1")
    elif imc <= 39.9:
        print ("Obesidade 2")
    else:
        print ("Obseidade 3")    
else:
    print ("Senha incorreta")