#
diasSemana = ('segunda',' terca',' quarta','quinta','sexta')
print(diasSemana)
print(diasSemana[2])
# lista, que pode ser manipulada
motos = ['srad 750', 'hunter 350',' twister 250']
print(motos)

motos.append('harley')
print(motos)

motos.pop(2)
print(motos)

for dias in diasSemana:
    print(f' {dias}-feira')

motos.sort()
print(motos)

for i in motos:
    print(i)

    agendaTelefonica = {
        'thiago': '(11) 9 968370424',
        'fabio': '(11) 9 9999999',
        'pedro': '(11) 9 430995205'
        
     }
    
    print(agendaTelefonica['thiago'])

print()

for i in agendaTelefonica:
        print(f'contatos: {i}, telefone: {agendaTelefonica[i]}')

            