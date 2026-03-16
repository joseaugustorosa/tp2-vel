

# 1 - Otimização de Código Quadrático com Hash Table
# Implemente uma função que encontre o maior número único de uma lista
# utilizando dois laços aninhados. Instrumente o código para contar o número
# de comparações realizadas. Reescreva a função utilizando uma hash table,
# garantindo complexidade O(N). Instrumente a versão otimizada para contabilizar
# acessos à estrutura. Execute ambas as versões com listas de tamanhos distintos.

def maior_unico_quadratico(lista):
    comparacoes=0
    maior = None
    for i in range( len(lista)):
        unico = True
        for j in range(len(lista)):
            comparacoes += 1
            if i != j and lista[i] == lista[j]:
                unico = False
                break
        if unico and (maior is None or lista[i] > maior):
            maior = lista[i]
    return maior, comparacoes


def maior_unico_hash(lista):
    acessos = 0
    contagem = {}
    for x in lista:
        acessos += 1
        contagem[x]= contagem.get(x,0) + 1
    maior = None
    for x in lista:
        acessos += 1
        if contagem[x] == 1 and (maior is None or x > maior):
            maior = x
    return maior, acessos


def exercicio_1():
    for n in [10, 100, 500]:
        lista = list(range(n)) + [n - 1]
        v1, c1 = maior_unico_quadratico(lista)
        v2, a2 = maior_unico_hash(lista)
        print(f'n={n}: quadrático comparacoes={c1}, hash acessos={a2}')


# 2 - Interseção de Arrays em Tempo Linear
# Implemente uma função que receba dois arrays e retorne seus elementos em comum.
# Não utilize funções prontas de interseção. Utilize uma hash table para
# armazenar os elementos do primeiro array. Garanta complexidade O(N).

def intersecao_arrays(arr1,arr2):
    conjunto={}
    for x in arr1:
        conjunto[x]=True
    resultado=[]
    for x in arr2:
        if x in conjunto:
            resultado.append(x)
    return resultado


# 3 - Detecção do Primeiro Valor Duplicado
# Implemente uma função que receba um array de strings e retorne o primeiro
# valor duplicado encontrado. Existe exatamente um par duplicado. Utilize
# hash table para controlar elementos já processados. O(N).

def primeiro_duplicado(arr):
    vistos = set()
    for s in arr:
        if s in vistos:
            return s
        vistos.add(s)
    return None


# 4 - Letra Ausente do Alfabeto
# Identifique a letra ausente do alfabeto (a-z) em uma string. Ignore
# maiúsculas, espaços, números e pontuação. Use estrutura auxiliar para
# marcar presença. Descreva complexidade: O(N).

def letra_ausente(s):
    presente=[False]*26
    for c in s.lower():
        if 'a'<=c<='z':
            presente[ord(c)-ord('a')]=True
    for i in range(26):
        if not presente[i]:
            return chr(ord('a') + i)
    return None


# 5 - Primeiro Caractere Não Repetido
# Retorne o primeiro caractere não repetido da string. Conte frequência,
# preserve ordem na verificação. O(N).

def primeiro_caractere_nao_repetido(s):
    freq={}
    for c in s:
        freq[c]=freq.get(c,0)+1
    for c in s:
        if freq[c] == 1:
            return c
    return None


# 6 - Implementação e Análise do Selection Sort
# Implemente Selection Sort sem funções prontas. Instrumente para contar
# comparações e trocas. Execute com listas em diferentes estados.
# Complexidade: O(N²) em todos os casos.

def selection_sort_instrumentado(lista):
    arr=lista[:]
    comparacoes=0
    trocas=0
    n=len(arr)
    for i in range(n-1):
        min_idx=i
        for j in range(i+1,n):
            comparacoes += 1
            if arr[j] < arr[min_idx]:
                min_idx = j
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            trocas += 1
    return arr, comparacoes, trocas


# 7 - Implementação e Análise do Insertion Sort
# Implemente Insertion Sort. Instrumente comparações e deslocamentos.
# Teste com listas quase ordenadas e invertidas.
# Melhor caso (já ordenada): O(N). Pior caso (invertida): O(N²).

def insertion_sort_instrumentado(lista):
    arr=lista[:]
    comparacoes=0
    deslocamentos=0
    n=len(arr)
    for i in range(1,n):
        chave=arr[i]
        j=i-1
        while j >= 0:
            comparacoes += 1
            if arr[j]>chave:
                arr[j+1]=arr[j]
                deslocamentos+=1
                j-=1
            else:
                break
        arr[j+1]=chave
    return arr, comparacoes, deslocamentos




# 9 - Implementação de Pilha com Controle de Erros
# Classe Stack baseada em array. Tratar overflow (inserção em pilha cheia) e
# underflow (remoção em pilha vazia). Demonstrar sequência e estado interno.

class Stack:
    def __init__(self, capacidade):
        self.capacidade = capacidade
        self.dados = []
        self.topo = -1

    def push(self, valor):
        if self.topo >= self.capacidade - 1:
            raise OverflowError('Pilha cheia: overflow')
        self.dados.append(valor)
        self.topo += 1

    def pop(self):
        if self.topo < 0:
            raise IndexError('Pilha vazia: underflow')
        valor = self.dados.pop()
        self.topo -= 1
        return valor

    def estado_interno(self):
        return {"dados":self.dados[:],"topo":self.topo,"tamanho":len(self.dados)}


# 10 - Implementação de Fila com Ponteiros
# Classe Queue com capacidade fixa. Ponteiros para início e fim. Validar FIFO.

class Queue:
    def __init__(self, capacidade):
        self.capacidade = capacidade
        self.dados=[None]*capacidade
        self.inicio=0
        self.fim=0
        self.tamanho=0

    def enqueue(self, valor):
        if self.tamanho >= self.capacidade:
            raise OverflowError("Fila cheia")
        self.dados[self.fim] = valor
        self.fim=(self.fim+1)%self.capacidade
        self.tamanho += 1

    def dequeue(self):
        if self.tamanho == 0:
            raise IndexError("Fila vazia: underflow")
        valor = self.dados[self.inicio]
        self.dados[self.inicio] = None
        self.inicio=(self.inicio+1)%self.capacidade
        self.tamanho -= 1
        return valor

    def estado_interno(self):
        return {
            "dados":self.dados[:],
            "inicio":self.inicio,
            "fim":self.fim,
            "tamanho":self.tamanho,
        }


# 11 - Reversão de String Utilizando Pilha
# Inverta uma string usando pilha. Sem slicing nem funções prontas de reversão.
# Empilhar e desempilhar explicitamente.

def reverter_string_pilha(s):
    pilha=[]
    for c in s:
        pilha.append(c)
    resultado=[]
    while pilha:
        resultado.append(pilha.pop())
    return ''.join(resultado)



if __name__=="__main__":
    print('1')
    exercicio_1()

    print(" 2 ")
    print(intersecao_arrays([1,2,3,4],[3,4,5,6]))

    print(' 3 ')
    print(primeiro_duplicado(['a','b','c','b','d']))

    print(" 4 ")
    print(letra_ausente("abcdefghijklmnopqrstuvwxyz"))
    print(letra_ausente("abcdefghijklmnopqstuvwxyz"))

    print(" 5 -")
    print(primeiro_caractere_nao_repetido("abacabad"))

    print(" 6 ")
    lst=[64,25,12,22,11]
    ordenada,comp,trocas=selection_sort_instrumentado(lst)
    print(f'Ordenada: {ordenada}, comparacoes: {comp}, trocas: {trocas}')

    print(" 7 ")
    lst=[64,25,12,22,11]
    ordenada,comp,desl=insertion_sort_instrumentado(lst)
    print(f'Ordenada: {ordenada}, comparacoes: {comp}, deslocamentos: {desl}')

    print(" 9 ")
    p = Stack(3)
    p.push(1)
    print(p.estado_interno())
    p.push(2)
    print(p.estado_interno())
    p.pop()
    print(p.estado_interno())

    print(" 10 ")
    q = Queue(3)
    q.enqueue(1)
    q.enqueue(2)
    print(q.estado_interno())
    print(q.dequeue(), q.dequeue())

    print(" 11 ")
    print(reverter_string_pilha("hello"))

    
