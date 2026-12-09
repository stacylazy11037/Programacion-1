respuesta=input("Ingresa una palaba palindroma \n")
respuesta_sinespacios=respuesta.replace(" ", "") #<-- Se eliminan los espacios de la palabra ingresada
respuesta_reves= ""

for i in range(len(respuesta_sinespacios) - 1, -1, -1): #<-- Se recorre la palabra de atras hacia adelante
    respuesta_reves+=respuesta_sinespacios[i]
    
if respuesta_reves==respuesta_sinespacios: #<-- Se compara la palabra original con la palabra al reves
    print("La palabra SI es palindroma, W palabra")
    
else:
    print("La palabra NO es palindroma")

    