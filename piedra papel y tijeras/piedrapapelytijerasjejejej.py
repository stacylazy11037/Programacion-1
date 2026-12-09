import random
print("1) Piedra \n 2) Papel \n 3) Tijeras")
usuario=int(input("Elige tu opción (1,2,3):\n"))
maq=random.randint(1,3) #<------ ESTO LO Q HACE ES QUE LA MAQUINA ELIGA UN NUMERO ALEATORIO ENTRE 1 Y 3 YUPP

if usuario<1 or usuario>3: #<------ ESTO LO Q HACE ES QUE SI EL USUARIO PONE UN NUMERO MENOR A 1 O MAYOR A 3, LE DICE Q PONGA UN NUMERO VALIDO
    print ("ELIGE UN NUMERO VALIDO")

if usuario==maq:
    print ("Empate loool")
else:
    if usuario==1 and maq==2 or usuario==2 and maq==3 or usuario==3 and maq==1: #Condición de perdida
        print ("Perdiste chale")
    else:
        if usuario==1 and maq==3 or usuario==2 and maq==1 or usuario==3 and maq==2: #Condición de victoria.
            print ("Ganaste gg")
    
print("Tu rival puso",maq) #Lo que puso la maquina, para que el usuario sepa que puso la maquina.