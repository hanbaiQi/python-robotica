ordenes = ["adelante", "izquierda", "adelante", "derecha", "izquierda", "derecha", "adelante", "izquierda"]
izquierda = 0
derecha = 0

for orden in ordenes:
    if orden == 'izquierda':
        izquierda += 1
    if orden == 'derecha':
        derecha += 1

print(izquierda)
print(derecha)