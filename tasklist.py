
def show_tasks(tasks):
    if not tasks:
        print("登録された課題がありません。")
        return

    print("\n===== 課題一覧 =====")

    for i, task in enumerate(tasks, 1):
        status = "提出済み" if task["completed"] else "未提出"

        print(f"{i}. {task['name']}")
        print(f"   提出期限: {task['deadline']}")
        print(f"   提出状況: {status}")


def sort_tasks(tasks):
    sorted_tasks = sorted(
        tasks,
        key=lambda task: task["deadline"]
    )

    print("\n===== 提出期限順 =====")
    show_tasks(sorted_tasks)
