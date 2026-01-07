import json

ARQUIVO_TAREFAS = "tarefas.json"

def carregar_tarefas():
    try:
        with open(ARQUIVO_TAREFAS, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []

def salvar_tarefas(tarefas):
    with open(ARQUIVO_TAREFAS, "w", encoding="utf-8") as arquivo:
        json.dump(tarefas, arquivo, ensure_ascii=False, indent=4)

def adicionar_tarefa(tarefas):
    titulo = input("Digite a tarefa: ")
    tarefa = {
        "titulo": titulo,
        "concluida": False
    }
    tarefas.append(tarefa)
    salvar_tarefas(tarefas)
    print("Tarefa adicionada com sucesso.")

def listar_tarefas(tarefas):
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return

    for indice, tarefa in enumerate(tarefas):
        status = "✔" if tarefa["concluida"] else "✖"
        print(f"{indice + 1}. [{status}] {tarefa['titulo']}")

def concluir_tarefa(tarefas):
    listar_tarefas(tarefas)
    try:
        numero = int(input("Digite o número da tarefa concluída: "))
        tarefas[numero - 1]["concluida"] = True
        salvar_tarefas(tarefas)
        print("Tarefa marcada como concluída.")
    except (ValueError, IndexError):
        print("Número inválido.")

def menu():
    print("\n--- GERENCIADOR DE TAREFAS ---")
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Concluir tarefa")
    print("4 - Sair")

def main():
    tarefas = carregar_tarefas()

    while True:
        menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar_tarefa(tarefas)
        elif opcao == "2":
            listar_tarefas(tarefas)
        elif opcao == "3":
            concluir_tarefa(tarefas)
        elif opcao == "4":
            print("Saindo do programa.")
            break
        else:
            print("Opção inválida.")

main()
