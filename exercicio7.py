'''
Crie uma classe Tarefa com os atributos descricao e status
(inicialmente 'pendente');
#Adicione métodos para:

Alterar o status para 'concluída'(marcar_como_concçuida).
Exibir os detalhes da tarefa (exibir_tarefa).

'''

class Tarefa:
    def __init__(self, descricao):
        self.descricao = descricao
        self.status = 'Pendente'

    def marcar_como_concluída(self):
        self.status = 'Concluida'

    def exibir_tarefa(self):
        print(f'Tarefa: {self.descricao}, Status: {self.status}')

tarefa = Tarefa('Estudar Python')
tarefa.exibir_tarefa()
tarefa.marcar_como_concluída()
tarefa.exibir_tarefa()