n=int(input("Numero kawaaaii=\n"))

suma=0

for i in range (1, n):
    if n%i==0:
        suma+=i

print(f"La suma de todos los divisores de {n} sin incluirlo es {suma}")

if n==suma:
    print (f"El numero {n} es perfecto KAWAIII")
else:
    print ("Emmm ese numero no es perfecto... problematico!")
    