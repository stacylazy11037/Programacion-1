n=int(input("Numero=\n"))

suma=0 #<-- Se inicializa la variable suma en 0

for i in range (1, n): #<-- Se recorre el rango de 1 hasta n-1 para encontrar los divisores del numero ingresado
    if n%i==0:
        suma+=i

print(f"La suma de todos los divisores de {n} sin incluirlo es {suma}") #<-- Se imprime la suma de los divisores del numero ingresado sin incluirlo

if n==suma: #<-- Se compara la suma de los divisores con el numero ingresado para determinar si es perfecto o no
    print (f"El numero {n} es perfecto")
else:
    print ("Emmm ese numero no es perfecto... problematico!")
    
