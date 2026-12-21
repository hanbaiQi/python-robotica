cerca = 5
media = 20
lejos = 50

print('distancia:', cerca)
if cerca < 10:
    print('atras')
elif cerca < 30:
    print('lento')
else:
    print('adelante')

print('distancia:', media)
if media < 10:
    print('atras')
elif media < 30:
    print('lento')
else:
    print('adelante')

print('distancia:', lejos)
if lejos < 10:
    print('atras')
elif lejos < 30:
    print('lento')
else:
    print('adelante')