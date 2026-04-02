# Expande o exercício anterior de modo a ser possível o utilizador introduzir a lista de notas do aluno através de um ciclo while e o input ser lido através do input().
 #• Deve sair e apresentar a média das notas quando o utilizador introduzir -1. 

num_student = input("Numero de estudante:")
name = input("Name:")
curso = input("Curso:")
notas = []
nota = int  
print("Introduza as notas (-1 para terminar)")

while not nota == -1:
   nota = int(input())
   notas.append (nota)
   
avg = sum(notas) / len(notas)
print(f"Olá {name} [{num_student}] Bem vindo ao curso {curso}\n Media {avg}")