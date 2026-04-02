#Escreve um programa Python para somar listas recursivas usando recursão


def soma(i):
    total = 0
    for num in i:
        if isinstance(num, (list)):  # ou if type(num) == list:
            total += soma(num)  
        else:
            total += num                   
    return total

lista = [1, 2, [3, 4], [5, 6]]

print(soma(lista))