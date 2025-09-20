# functions.py
import pandas as pd

# Função de Busca Sequencial
def busca_sequencial(lista, insumo):
    """Busca sequencial para encontrar um insumo no registro"""
    for i in range(len(lista)):
        if lista[i]['Nome Insumo'] == insumo:
            return i  # Retorna o índice do item encontrado
    return -1  # Retorna -1 se o item não for encontrado

# Função de Busca Binária (Lista deve ser ordenada previamente)
def busca_binaria(lista, insumo):
    """Busca binária para encontrar um insumo no registro (lista deve estar ordenada)"""
    low = 0
    high = len(lista) - 1
    while low <= high:
        mid = (low + high) // 2
        if lista[mid]['Nome Insumo'] == insumo:
            return mid
        elif lista[mid]['Nome Insumo'] < insumo:
            low = mid + 1
        else:
            high = mid - 1
    return -1  # Retorna -1 se o item não for encontrado


# Algoritmos de Ordenação

# Merge Sort
def merge_sort(lista):
    """Merge Sort para ordenar a lista por quantidade consumida"""
    if len(lista) > 1:
        meio = len(lista) // 2
        esquerda = lista[:meio]
        direita = lista[meio:]

        merge_sort(esquerda)
        merge_sort(direita)

        i = j = k = 0
        while i < len(esquerda) and j < len(direita):
            if esquerda[i]['Quantidade Consumida'] < direita[j]['Quantidade Consumida']:
                lista[k] = esquerda[i]
                i += 1
            else:
                lista[k] = direita[j]
                j += 1
            k += 1

        while i < len(esquerda):
            lista[k] = esquerda[i]
            i += 1
            k += 1

        while j < len(direita):
            lista[k] = direita[j]
            j += 1
            k += 1


# Quick Sort
def quick_sort(lista, low, high):
    """Quick Sort para ordenar a lista por quantidade consumida"""
    if low < high:
        pi = particionar(lista, low, high)
        quick_sort(lista, low, pi - 1)  # Correção: Recursão na metade esquerda
        quick_sort(lista, pi + 1, high)  # Correção: Recursão na metade direita

def particionar(lista, low, high):
    """Função auxiliar para particionar a lista no Quick Sort"""
    pivot = lista[low]['Quantidade Consumida']  # Escolhe o pivot
    left = low + 1
    right = high

    while True:
        # Move left para a direita enquanto 'Quantidade Consumida' for menor ou igual ao pivot
        while left <= right and lista[left]['Quantidade Consumida'] <= pivot:
            left = left + 1
        # Move right para a esquerda enquanto 'Quantidade Consumida' for maior que o pivot
        while lista[right]['Quantidade Consumida'] > pivot:
            right = right - 1
        if left <= right:
            lista[left], lista[right] = lista[right], lista[left]  # Troca os elementos
        else:
            break

    lista[low], lista[right] = lista[right], lista[low]  # Coloca o pivot no lugar correto
    return right  # Retorna a posição do pivot para a próxima iteração
