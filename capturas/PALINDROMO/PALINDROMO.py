respuesta=input("Ingresa una palaba palindroma \n")
respuesta_sinespacios=respuesta.replace(" ", "")
respuesta_reves= ""

for i in range(len(respuesta_sinespacios) - 1, -1, -1):
    respuesta_reves+=respuesta_sinespacios[i]
    
if respuesta_reves==respuesta:
    print("La palabra SI es palindroma, W palabra")
    
else:
    print("La palabra NO es palindroma")