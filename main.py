import os, sys, json

from datetime import datetime
from enum import StrEnum

"""
Autor: Axel Felix
Fecha: 05/10/2025
Descripción: Script para seguimiento de tareas pendientes.
"""

FILE_NAME = "data_task.json"
HELP_DESCRIPTION = """
---------------------- TASK TRACKER ----------------------
Options: [option] [args]

add [description], delete [id], update [id] [description], 
mark-in-progress [id], mark-done [id], 
list, list-in-progress, list-done
"""
TIME_FORMAT = "%d/%m/%Y, %I:%M %p"


class State(StrEnum):
    TODO = "todo"
    IN_PROGRESS = "in-progress"
    DONE = "done"


def main():
    # Create if not exist
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as f:
            f.write("[]")
        print(f"File '{FILE_NAME}' not found, created a new file in site. \n--- Try again ---")
        return
    
    if len(sys.argv) == 1:
        print(HELP_DESCRIPTION)
        return
    
    option = sys.argv[1]
    match option:
        case "add":
            add(sys.argv[2])

        case "delete":
            delete(sys.argv[2])

        case "update":
            update(sys.argv[2], sys.argv[3])
            
        case "mark-in-progress":
            mark_status(sys.argv[2], State.IN_PROGRESS)

        case "mark-done":
            mark_status(sys.argv[2], State.DONE)

        case "list":
            if len(sys.argv) == 2:
                list_all()
            elif sys.argv[2] in [State.TODO, State.IN_PROGRESS, State.DONE]:
                status_filter(sys.argv[2])
            else:
                print(f"Option not valid. Please try again. 'list [{State.TODO}, {State.IN_PROGRESS}, {State.DONE}]'.")

        case _:
            print("Option not valid. Please try again.")


def list_all():
    with open(FILE_NAME, "r") as f:
        data = json.load(f)
    # Show task
    print(f"--------------------------------------------------------------------------------------")
    for i, j in data.items():
        print(f"{i} || {j["description"]} || {j["status"]} || {j["create_at"]} || {j["update_at"]}")
        print(f"--------------------------------------------------------------------------------------")


def status_filter(status: str):
    with open(FILE_NAME, "r") as f:
        data = json.load(f)
    # Filter and show task
    print(f"--------------------------------------------------------------------------------------")
    for i, j in data.items():
        if data[str(i)]["status"] == status:
            print(f"{i} ||| {j["description"]} ||| {j["status"]} ||| {j["create_at"]} ||| {j["update_at"]}")
            print(f"--------------------------------------------------------------------------------------")


def mark_status(id: int, status: str):
    with open(FILE_NAME, "r") as f:
        data = json.load(f)
    
    try:
        data[id].update({"status": status})
        data[id].update({"update_at": datetime.now().strftime(TIME_FORMAT)})
    except KeyError as e:
        print(f"{type(e).__name__}: Reference ID {e} does not exist. Please try again.")
    
    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=4)


def add(description: str):
    with open(FILE_NAME, "r") as f:
        data = json.load(f)
    
    # Get next number ID
    id_num: int = 0
    for i in range(len(data) + 1):
        if str(i) not in data.keys():
            id_num = i
            break
    # Structure new task
    new_task = {
        "description" : description,
        "status" : "todo",
        "create_at" : datetime.now().strftime(TIME_FORMAT),
        "update_at" : ""
    }
    # Update data
    data[str(id_num)] = new_task
    # Save change
    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=4)


def delete(id: int):
    with open(FILE_NAME, "r") as f:
        data = json.load(f)
    
    try:
        data.pop(id)
    except KeyError as e:
        print(f"{type(e).__name__}: Reference ID {e} does not exist. Please try again.")

    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=4)


def update(id: int, description: str):
    with open(FILE_NAME, "r") as f:
        data = json.load(f)

    try:
        data[id].update({"description": description})
        data[id].update({"update_at": datetime.now().strftime(TIME_FORMAT)})
    except KeyError as e:
        print(f"{type(e).__name__}: Reference ID {e} does not exist. Please try again.")

    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=4)


if __name__ == "__main__":
    main()
