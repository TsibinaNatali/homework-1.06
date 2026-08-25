# менеджер задач
TASK_FILE = "tasks.txt"
def show_tasks():
    try:
        with open(TASK_FILE,'r',encoding="utf8") as file:
            tasks = file.readlines()

        if not tasks:
            print("\nменеджер задач пуст ")
            return []

        print("\n-----Ваши задачи-----")
        for index, task in enumerate(tasks,1):
            print(f"{index} .{task.strip()}")
        print("-------------------------------")
        return tasks
    except FileNotFoundError:
        print("список задач пуст")
        return []



def add_task():
    new_task = input("\nВведите новую зада\n")
    if new_task:
        with open(TASK_FILE,'a',encoding="utf8") as file:
            file.write(new_task + "\n")
            print("задача успешно добавлена")
    else:
        print("нельзя добавить пустую задачу")

def delete_task():
    tasks = show_tasks()
    if not tasks:
        return
    try:
        task_num = int(input("введите номер задачи для удаления\n"))
        if 1 <= task_num <= len(tasks):
            removed = tasks.pop(task_num-1)
            with open(TASK_FILE,'w',encoding="utf8")as file:
                file.writelines(tasks)
                print(f"Задача {removed.strip()} успешно удалена")
        else:
            print("Задачи с таким номером не существует")
    except ValueError:
        print("введите корректное число")

def clear_tasks():
    confirm = input("Вы действительно хотите удалить все задачи? да/нет\n").strip().lower()
    if confirm == "да":
        with open(TASK_FILE,'w',encoding="utf8")as file:
           pass
        print("все задачи успешно удалены")
    else:
        print("отмена очистки")



while True:
    print("\t\tМЕНЕДЖЕР ЗАДАЧ\t\t")
    print("""1. Создать новую задачу
     2. удалить задачу
     3. посмотреть список задач
     4. очистить менеджер задач
     5. выйти из программы""")
    task = input("выберите действие от 1 до 5\n")
    if task == "1":
        while True:
            add_task()
            task1 = input("хотите добавить еще задачу  да/нет\n").strip().lower()
            if task1 != "да":
                break
    elif task == "2":
        delete_task()
    elif task == "3":
        show_tasks()
    elif task == "4":
        clear_tasks()
    elif task == "5":
        break
    else:
        print("неверный ввод, введите от 1 до 5 ")
