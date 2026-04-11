from task_manager import *
def main():
    task_list = load_task()
    print('''
          Task Manager 2.0 
    ********************************
          1)List All Tasks
          2)Add New Task
          3)Update Task
          4)Delete Task
          5)List pending tasks
          6)List completed tasks
          7)List not done tasks
          8)EXIT''')
    while True:
        option = int(input("Enter an option: "))
        match option:
            case 1:
                list_all_task(task_list)
            case 2:
                add_task(task_list)
            case 3:
                update_task(task_list)
            case 4:
                delete_task(task_list)
            case 5:
                list_pending_tasks(task_list)
            case 6:
                list_completed_tasks(task_list)
            case 7:
                list_not_done_tasks(task_list)
            case 8:
                break
            case _:
                print(f" Invalid {option= }")

if __name__ == "__main__":
    main()