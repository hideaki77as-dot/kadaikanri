
def change_status(tasks):
    if not tasks:
        print("登録された課題がありません。")
        return

    for i, task in enumerate(tasks, 1):
        status = "提出済み" if task["completed"] else "未提出"
        print(f"{i}. {task['name']} ({status})")

    try:
        number = int(input("状況を変更する課題の番号: "))

        if 1 <= number <= len(tasks):
            task = tasks[number - 1]
            task["completed"] = not task["completed"]

            status = "提出済み" if task["completed"] else "未提出"
            print(f"{task['name']}を{status}に変更しました。")
        else:
            print("正しい番号を入力してください。")

    except ValueError:
        print("数字を入力してください。")


def show_progress(tasks):
    total = len(tasks)

    if total == 0:
        print("登録された課題がありません。")
        return

    completed = sum(
        1 for task in tasks if task["completed"]
    )

    rate = completed / total * 100

    print("\n===== 課題の進捗状況 =====")
    print(f"課題総数: {total}件")
    print(f"提出済み: {completed}件")
    print(f"未提出: {total - completed}件")
    print(f"完了率: {rate:.1f}%")
