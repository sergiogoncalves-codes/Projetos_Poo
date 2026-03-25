class Produto:
    def __init__(self, codProduto, descricao, custo, preco):
        self.codProduto = codProduto
        self.descricao = descricao
        self.custo = custo
        self.preco = preco
    def setCodProduto(self, codProduto):
        self.codProduto = codProduto
    def setDescricao(self, descricao):
        self.descricao = descricao
    def setCusto(self, custo):
        self.custo = custo
    def setPreco(self, preco):
        if (self.preco != None) and (self.preco * 0.90 <= preco <= self.preco * 1.1):
            self.preco = preco
        elif self.preco == None or self.preco == 0:
            self.preco = preco
        else:
            print("Valor invalida, tente novamente")

    def getCodProduto(self):
        return self.codProduto
    def getDescricao(self):
        return self.descricao
    def getCusto(self):
        return self.custo
    def getPreco(self):
        return self.preco
    def calcularMargem(self):
        margem = ((self.preco - self.custo) / self.preco) * 100
        return margem



produtos_lista = []

while True:
    print("---Menu---")
    print("(1) Cadastrar Produto")
    print("(2) Listar produtos")
    print("(3) Calcular a margem")
    print("(4) Alterar dados de um produto")
    print("(5) Sair")
    comando = input("Escolha uma opção: ")
   
    if comando == "1":
        codProduto = int(input("Informar código do Produto:"))
        descricao = input("Informar descrição do Produto:")
        custo = float(input("Informar custo:"))
        preco = float(input("Informar preço:"))
        produto = Produto(codProduto, descricao, custo, preco)
        produtos_lista.append(produto)
    elif comando == "2":
        if produtos_lista == []:
            print("Não há produtos na lista")
        else:    
            print(produtos_lista)
    elif comando == "3":
        pass
    elif comando == "4":
        pass
    elif comando == "5":
        print("Programa encerrado")
        break
# allloooooo