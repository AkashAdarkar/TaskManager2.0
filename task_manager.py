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


def add_task(task_list):
    time = datetime.datetime.now()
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

    

def update_task():
    pass

def delete_task():
    pass

def list_all_task():
    pass

def list_completed_tasks():
    pass

def list_pending_tasks():
    pass

def list_not_done_tasks():
    pass


def save_task(task_list):
    with open('tasks.json','w') as file:
        json.dump(task_list,file,indent = 4)