class No:
    def __init__(self, chave):
        self.chave = chave
        self.esq = None
        self.dir = None
        self.altura = 1

def altura(no):
    if no is not None:
        return no.altura
    else:
        return 0

def fator_balanceamento(no):
    if no is not None:
        return altura(no.esq) - altura(no.dir)
    else:
        return 0

def rotacao_direita(y):
    x = y.esq
    t2 = x.dir
    x.dir = y
    y.esq = t2
    y.altura = 1 + max(altura(y.esq), altura(y.dir))
    x.altura = 1 + max(altura(x.esq), altura(x.dir))
    return x

def rotacao_esquerda(x):
    y = x.dir
    t2 = y.esq
    y.esq = x
    x.dir = t2
    x.altura = 1 + max(altura(x.esq), altura(x.dir))
    y.altura = 1 + max(altura(y.esq), altura(y.dir))
    return y

def rebalancear(no, chave):
    no.altura = 1 + max(altura(no.esq), altura(no.dir))
    fb = fator_balanceamento(no)

    if fb > 1 and chave < no.esq.chave:
        return rotacao_direita(no)
    if fb < -1 and chave > no.dir.chave:
        return rotacao_esquerda(no)
    if fb > 1 and chave > no.esq.chave:
        no.esq = rotacao_esquerda(no.esq)
        return rotacao_direita(no)
    if fb < -1 and chave < no.dir.chave:
        no.dir = rotacao_direita(no.dir)
        return rotacao_esquerda(no)

    return no

def inserir(no, chave):
    if no is None:
        return No(chave)
    if chave < no.chave:
        no.esq = inserir(no.esq, chave)
    elif chave > no.chave:
        no.dir = inserir(no.dir, chave)
    else:
        return no
    return rebalancear(no, chave)

def menor_no(no):
    atual = no
    while atual is not None and atual.esq is not None:
        atual = atual.esq
    return atual

def remover(no, chave):
    if no is None:
        return None

    if chave < no.chave:
        no.esq = remover(no.esq, chave)
    elif chave > no.chave:
        no.dir = remover(no.dir, chave)
    else:
        if no.esq is None and no.dir is None:
            return None
        if no.esq is None and no.dir is not None:
            return no.dir
        if no.dir is None and no.esq is not None:
            return no.esq
        sucessor = menor_no(no.dir)
        no.chave = sucessor.chave
        no.dir = remover(no.dir, sucessor.chave)

    no.altura = 1 + max(altura(no.esq), altura(no.dir))
    fb = fator_balanceamento(no)

    if fb > 1 and fator_balanceamento(no.esq) >= 0:
        return rotacao_direita(no)
    if fb > 1 and fator_balanceamento(no.esq) < 0:
        no.esq = rotacao_esquerda(no.esq)
        return rotacao_direita(no)
    if fb < -1 and fator_balanceamento(no.dir) <= 0:
        return rotacao_esquerda(no)
    if fb < -1 and fator_balanceamento(no.dir) > 0:
        no.dir = rotacao_direita(no.dir)
        return rotacao_esquerda(no)

    return no

def em_ordem(no, out):
    if no is None:
        return
    em_ordem(no.esq, out)
    out.append(no.chave)
    em_ordem(no.dir, out)

def pre_ordem(no, out):
    if no is None:
        return
    out.append(no.chave)
    pre_ordem(no.esq, out)
    pre_ordem(no.dir, out)

if __name__ == "__main__":
    chaves = [30, 20, 40, 10, 25, 35, 50, 5, 15, 27, 45, 60]
    raiz = None
    for c in chaves:
        raiz = inserir(raiz, c)

    raiz = remover(raiz, 25)

    ordem, pre = [], []
    em_ordem(raiz, ordem)
    pre_ordem(raiz, pre)

    print("em ordem:", ordem)
    print("pré-ordem:", pre)
