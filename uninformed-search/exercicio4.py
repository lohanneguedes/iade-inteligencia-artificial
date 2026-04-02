# Expanda o exercício anterior de modo a que todos os dados relativos ao aluno estejam armazenados num objeto.
 #• Deverá separar a função anteriormente criada em duas:
 #• Uma para obter novas notas do aluno.
 #• Uma para devolver a média do aluno.
 #• Atenção: as notas devem também ser armazenadas dentro de cada objeto.

class Pessoa: 
    def __init__(self):
        self.name = ""
        self.num_student = 0
        self.curso = ""
        self.notas = [] 

    def inserir_dados(self):
        self.num_student = input("Numero de estudante:")
        self.name = input("Name:")
        self.curso = input("Curso:")
    
    def inserir_notas(self):
        notas = []
        nota = 0
        print("Introduza as notas (-1 para terminar)")

        while not nota == -1:
            nota = int(input())
            notas.append (nota)
        
        self.notas = notas


    def media(self):
        return sum(self.notas) / len(self.notas)
    
    def printar(self): 
        print(f"Olá {self.name} [{self.num_student}] Bem vindo ao curso {self.curso}\n Media {self.media()} {self.notas}")        


lolo = Pessoa()
lolo.inserir_dados()
lolo.inserir_notas()
lolo.printar()
