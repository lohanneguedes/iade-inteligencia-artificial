#Expanda o exercício anterior de modo a criar uma função na qual irá pedir ao utilizador as notas e devolver a media.
 #• Nota: atenção às variaveis globals e locais.

num_student = input("Numero de estudante:")
name = input("Name:")
curso = input("Curso:")

def get_notas():
    notas = []
    nota = 0
    print("Introduza as notas (-1 para terminar)")

    while not nota == -1:
        nota = int(input())
        notas.append (nota)
        
    return notas
    
def cal_avg(notas):
    avg = sum(notas) / len(notas)
    print(f"Olá {name} [{num_student}] Bem vindo ao curso {curso}\n Media {avg}")   
    
notas = get_notas()
cal_avg(notas)