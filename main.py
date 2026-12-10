
import json
import register
import tasklist
import progress


def load_tasks():
    try:
        with open("tasks.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save_tasks(tasks):
    with open("tasks.json", "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=4)


def main():
    tasks = load_tasks()

    while True:
        print("\n===== 課題管理ツール =====")
        print("1. 課題登録")
        print("2. 課題削除")
        print("3. 課題一覧")
        print("4. 提出期限順に表示")
        print("5. 提出状況の変更")
        print("6. 完了率の表示")
        print("0. 終了")

        choice = input("番号を入力してください: ")

        if choice == "1":
            register.add_task(tasks)
        elif choice == "2":
            register.delete_task(tasks)
        elif choice == "3":
            tasklist.show_tasks(tasks)
        elif choice == "4":
            tasklist.sort_tasks(tasks)
        elif choice == "5":
            progress.change_status(tasks)
        elif choice == "6":
            progress.show_progress(tasks)
        elif choice == "0":
            save_tasks(tasks)
            break
        else:
            print("正しい番号を入力してください。")

        save_tasks(tasks)


if __name__ == "__main__":
    main()
