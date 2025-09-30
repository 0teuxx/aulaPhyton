# Nessa aula foi retratado o uso de Listas, For , While 
# Com testes e exercicios

#teste de dias da semana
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
#teste de for
for dias in diasSemana:
    print(f' {dias}-feira')

motos.sort()
print(motos)
#outro teste de for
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

# teste de while
'''
numSecreto = 8
palpite = int(input('escolha um nomero'))
while palpite != numSecreto:
     print('hahahaha eerou')
     palpite = int(input('escolha outro nomero'))
    
print(' vc acertou')
''' 
print('''
      
      jogo de numero par ....

      digite varios numeros o mais rapido o posdivel 

      cada numero par, voce ganha um ponto certo
      cada numero impar, vocre ganha um ponto errado

      para encerrar digite 0

                  .----.
      .---------. | == |
      |.-"""""-.| |----|
      ||       || | == |
      ||       || |----|
      |'-.....-'| |::::|
      `"")---(""` |___.|
     /:::::::::::\ _  "
    /:::=======:::\`\`\

 ''')
#placar
certo = 0
errado = 0
palpite = int(input('escolha um nomero'))

while True:
     if palpite == 0:
        print("jogo encerrado ")
        break
     if palpite %  2== 0:
          print('certo NUMERO PAR')
          #certo = certo +1
          certo += 1
          palpite=int(input('digite outro numero par'))
        
     elif palpite % 2 == 1:
          print('ERROU, digite outro numero PAR') 
          print('ganhou um ponto negativo')
          errado += 1
          palpite=int(input('digite outro numero par'))
       
 
print()
print('resultado do jogo:')       
print(f'       acertos {certo}')
print(f'       erros {errado}')
total = certo + errado 
resultado = certo/total


