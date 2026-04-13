import json
import datetime

def load_task():
    try:
        with open('tasks.json','r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return [] 


time = datetime.datetime.now()
def add_task(task_list):
    task_desc = input("enter a task: ")
    task_id = len(task_list)+1
    task  = {
        'task_id':task_id,
        'task_description':task_desc,
        'Added_on':time.strftime("%x %I:%M:%p"),
        'Status':'Pending'
    }
    task_list.append(task)
    save_task(task_list)

    

def update_task(task_list):
    list_all_task(task_list)
    task_id = int(input("enter an task id: "))-1
    print(task_list[task_id]['task_description'])
    # old_task = task_list[task_id]['task_description'] 
    new_task = input("enter updated task: ")
    # task_list[task_id].setdefault('task_description':old_task)
    if bool(new_task) :
        task_list[task_id]['task_description'] = new_task


    status = input("enter status :")
    match status.lower():
        case 'c' | 'completed':
            task_list[task_id]['Status'] = "Completed"
        case 'n' | 'not done':
            task_list[task_id]['Status'] = "Not done"
        case  _:
            task_list[task_id]['Status'] = "Pending"
            
    task_list[task_id]['updatedOn'] = time.strftime("%x %I:%M:%p")
    save_task(task_list)
    # updated_task = input("enter updated task: ")
    # task_list[]

def delete_task(task_list):
    list_all_task(task_list)
    opt = int(input("enter a option"))-1
    task_list.pop(opt)
    for i,task in enumerate(task_list):
        task['task_id'] = i+1
    save_task(task_list)

def list_all_task(task_list):
    for task in task_list:
        print(task)

def list_completed_tasks(task_list):
    for task in task_list:
        if task['Status'] == "Completed":
            print(task)
        
    

def list_pending_tasks(task_list):
    for task in task_list:
        if task['Status'] == "Pending":
            print(task)
        

def list_not_done_tasks(task_list):
    for task in task_list:
        if task['Status'] == "Not done":
            print(task)


def save_task(task_list):
    with open('tasks.json','w') as file:
        json.dump(task_list,file,indent = 4)