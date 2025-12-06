#Crie uma classe Livro com os atributos titulo e autor. Sobrescreva o método especial __str__ para que ao usar print em um objeto da classe ele exiba o titulo e o autor do livro no formato 'Titulo: <titulo>, Autor: <autor>'
class Livro:
    def __init__(self, titulo: str, autor: str):
        self.titulo = titulo
        self.autor = autor

    def __str__(self):
        return f'Titulo: {self.titulo}, Autor: {self.autor}'


livro = Livro('Python para iniciantes', 'João Silva')
print(livro)