import sys

tasks = []

def add_task(task):
    tasks.append(task)
    print(f"タスク '{task}' を追加しました。")

def list_tasks():
    if not tasks:
        print("タスクはありません。")
    else:
        print("タスク一覧:")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")

def main():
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
