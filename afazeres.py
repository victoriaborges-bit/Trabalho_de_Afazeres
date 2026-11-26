class Tarefa:
    def __init__(self, identificador, descricao, prioridade):
        self.identificador = identificador 
        self.descricao = descricao
        self.prioridade = prioridade
        self.situacao = "ativa"
def ler_inteiro(mensagem):
    while True:
        texto = input(mensagem)
        try:
            return int(texto)
        except ValueError:
            print("Valor invalido. Digite um numero inteiro.")
def buscar_tarefa(lista_tarefas, identificador):
    """Procura uma tarefa pelo identificador.
    Retorna a tarefa encontrada ou None se ela nao existir."""
    for tarefa in lista_tarefas:
        if tarefa.identificador == identificador:
            return tarefa
    return None
def nova_tarefa(lista_tarefas, proximo_id):
    descricao = input("Descricao da tarefa: ")
    while descricao.strip() == "":
        print("A descricao nao pode ficar vazia.")
        descricao = input("Descricao da tarefa: ")
    prioridade = ler_inteiro("Prioridade (numero): ")
    tarefa = Tarefa(proximo_id, descricao, prioridade)
    lista_tarefas.append(tarefa)
    print(f"Tarefa cadastrada com sucesso! Identificador: {proximo_id}")

    return proximo_id + 1

def visualizar_tarefas(lista_tarefas):
    """Mostra todas as tarefas cadastradas."""
    if len(lista_tarefas) == 0:
        print("Nenhuma tarefa cadastrada.")
        return

    print("-" * 50)
    print(f"{'ID':<5}{'PRIORIDADE':<12}{'SITUACAO':<12}DESCRICAO")
    print("-" * 50)
    for tarefa in lista_tarefas:
        print(f"{tarefa.identificador:<5}{tarefa.prioridade:<12}"
              f"{tarefa.situacao:<12}{tarefa.descricao}")
    print("-" * 50)
def concluir_tarefa(lista_tarefas):
    identificador = ler_inteiro("Identificador da tarefa a concluir: ")
    tarefa = buscar_tarefa(lista_tarefas, identificador)
    if tarefa is None:
        print("Erro: nao existe tarefa com esse identificador.")
    elif tarefa.situacao == "concluida":
        print("Essa tarefa ja esta concluida.")
    else:
        tarefa.situacao = "concluida"
        print("Tarefa concluida com sucesso!")
def reabrir_tarefa(lista_tarefas):
    identificador = ler_inteiro("Identificador da tarefa a reabrir: ")
    tarefa = buscar_tarefa(lista_tarefas, identificador)
    if tarefa is None:
        print("Erro: nao existe tarefa com esse identificador.")
    elif tarefa.situacao == "ativa":
        print("Essa tarefa ja esta ativa.")
    else:
        tarefa.situacao = "ativa"
        print("Tarefa reaberta com sucesso!")
def editar_tarefa(lista_tarefas):
    """Altera a descricao ou a prioridade de uma tarefa."""
    identificador = ler_inteiro("Identificador da tarefa a editar: ")
    tarefa = buscar_tarefa(lista_tarefas, identificador)
    if tarefa is None:
        print("Erro: nao existe tarefa com esse identificador.")
        return

    print("O que deseja alterar?")
    print("1 - Descricao")
    print("2 - Prioridade")
    opcao = ler_inteiro("Opcao: ")
    if opcao == 1:
        nova_descricao = input("Nova descricao: ")
        if nova_descricao.strip() == "":
            print("Erro: a descricao nao pode ficar vazia.")
            return
        tarefa.descricao = nova_descricao
        print("Descricao alterada com sucesso!")
    elif opcao == 2:
        tarefa.prioridade = ler_inteiro("Nova prioridade: ")
        print("Prioridade alterada com sucesso!")
    else:
        print("Opcao invalida. Nada foi alterado.")
def mostrar_menu():
    print("\n===== LISTA DE AFAZERES =====")
    print("1 - Nova tarefa")
    print("2 - Visualizar tarefas")
    print("3 - Concluir tarefa")
    print("4 - Reabrir tarefa")
    print("5 - Editar tarefa")
    print("0 - Sair")
def main():
    lista_tarefas = []  
    proximo_id = 1      
    while True:
        mostrar_menu()
        opcao = ler_inteiro("Escolha uma opcao: ")

        if opcao == 1:
            proximo_id = nova_tarefa(lista_tarefas, proximo_id)
        elif opcao == 2:
            visualizar_tarefas(lista_tarefas)
        elif opcao == 3:
            concluir_tarefa(lista_tarefas)
        elif opcao == 4:
            reabrir_tarefa(lista_tarefas)
        elif opcao == 5:
            editar_tarefa(lista_tarefas)
        elif opcao == 0:
            print("Programa encerrado. Ate mais!")
            break
        else:
            print("Opcao invalida. Tente novamente.")

main()