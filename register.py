
from datetime import datetime


def add_task(tasks):
    name = input("課題名を入力してください: ").strip()
    deadline = input("提出期限(YYYY-MM-DD): ")

    if not name:
        print("課題名を入力してください。")
        return

    try:
        dateline = datetime.strptime(deadline, "%Y-%m-%d").strftime("%Y-%m-%d")
    except ValueError:
        print("日付の形式が正しくありません。")
        return

    tasks.append({
        "name": name,
        "deadline": deadline,
        "completed": False
    })

    print("課題を登録しました。")


def delete_task(tasks):
    if not tasks:
        print("登録された課題がありません。")
        return

    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task['name']}")

    try:
        number = int(input("削除する課題の番号: "))

        if 1 <= number <= len(tasks):
            task = tasks.pop(number - 1)
            print(f"{task['name']}を削除しました。")
        else:
            print("正しい番号を入力してください。")

    except ValueError:
        print("数字を入力してください。")
