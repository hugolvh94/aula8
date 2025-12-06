#Implente uma classe chamada Produto com:
# *Atributos: nome, preço e estoque
# *Um método chamado vender que reduz o estoque ao vender o produto se houver unidades disponíveis
#Um método chamado repor que aumenta o estoque ao receber novas unidades

class Produto:
    def __init__(self, nome: str, preco: float, estoque: int):
        self.nome = nome
        self.preco = preco
        self.estoque = estoque

    def vender(self, quantidade: int):
        if(quantidade <= self.estoque):
            self.estoque -= quantidade
            print(f'Vendido {quantidade} unidade(s)')
        else:
            print('Estoque insuficiente')

    def repor(self, quantidade: int):
        self.estoque += quantidade
        print(f'Adicionando {quantidade} unidades(s)')


produto = Produto('Caneta', 2.50, 100)
produto.vender(10)
produto.repor(20)

print(f'Estoque atual: {produto.estoque}')