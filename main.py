import sys
import os

tasks = []

def load_tasks():
    if os.path.exists("tasks.txt"):
        with open("tasks.txt", "r", encoding="utf-8") as file:
            for line in file:
                tasks.append(line.strip())

def save_tasks():
    with open("tasks.txt", "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(task + "\n")

def add_task(task):
    tasks.append(task)
    save_tasks()
    print(f"タスク '{task}' を追加しました。")

def list_tasks():
    if not tasks:
        print("タスクはありません。")
    else:
        print("タスク一覧:")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")

def main():
    load_tasks()
    
    if len(sys.argv) < 2:
        print("使用法: python main.py [add|list] [タスク名]")
        return

    command = sys.argv[1]

    if command == "add" and len(sys.argv) == 3:
        add_task(sys.argv[2])
    elif command == "list":
        list_tasks()
    else:
        print("無効なコマンドです。")

if __name__ == '__main__':
    main()
