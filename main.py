import pandas as pd
from sklearn.preprocessing import LabelEncoder

FILE_NAME = "tasks.csv"


def load_tasks():
    try:
        return pd.read_csv(FILE_NAME)
    except FileNotFoundError:
        return pd.DataFrame(columns=["description", "priority"])


def save_tasks(df):
    df.to_csv(FILE_NAME, index=False)


def clean_dataframe(df):
    if "priority_encoded" in df.columns:
        df = df.drop(columns=["priority_encoded"])
    return df


def list_tasks(df):
    df = clean_dataframe(df)

    if df.empty:
        print("\nNo tasks available.\n")
    else:
        print("\nCurrent Tasks:")
        print(df.to_string(index=False))
        print()


def add_task(df):
    description = input("Enter task description: ").strip()
    priority_input = input("Enter priority (High / Medium / Low): ").strip().lower()

    priority_map = {
        "high": "High",
        "medium": "Medium",
        "low": "Low"
    }

    if priority_input not in priority_map:
        print("Invalid priority. Task not added.\n")
        return df

    priority = priority_map[priority_input]

    new_task = pd.DataFrame(
        [{"description": description, "priority": priority}]
    )

    df = pd.concat([df, new_task], ignore_index=True)
    save_tasks(df)

    print("Task added successfully.\n")
    return df


def remove_task(df):
    df = clean_dataframe(df)

    if df.empty:
        print("\nNo tasks to remove.\n")
        return df

    print("\nTasks:")
    for i, row in df.iterrows():
        print(f"{i + 1}. {row['description']} ({row['priority']})")

    try:
        index = int(input("Enter task number to remove: ").strip()) - 1
        if 0 <= index < len(df):
            df = df.drop(index).reset_index(drop=True)
            save_tasks(df)
            print("Task removed successfully.\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")

    return df


def prioritize_tasks(df):
    df = clean_dataframe(df)

    if df.empty:
        print("\nNo tasks to prioritize.\n")
        return df

    priority_order = {"High": 1, "Medium": 2, "Low": 3}
    df["priority_rank"] = df["priority"].map(priority_order)

    df = df.sort_values("priority_rank").drop("priority_rank", axis=1)

    print("\nPrioritized Tasks:")
    print(df.to_string(index=False))
    print()

    return df


def recommend_tasks(df):
    if df.empty:
        print("\nNo tasks to recommend.\n")
        return

    encoder = LabelEncoder()
    df["priority_encoded"] = encoder.fit_transform(df["priority"])

    recommended = df.sort_values("priority_encoded").head(3)

    print("\nRecommended Tasks:")
    print(recommended[["description", "priority"]].to_string(index=False))
    print()


def main():
    df = load_tasks()

    while True:
        print("Task Management App")
        print("1. List Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Prioritize Tasks")
        print("5. Recommend Tasks")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            list_tasks(df)
        elif choice == "2":
            df = add_task(df)
        elif choice == "3":
            df = remove_task(df)
        elif choice == "4":
            df = prioritize_tasks(df)
        elif choice == "5":
            recommend_tasks(df)
        elif choice == "6":
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.\n")


if __name__ == "__main__":
    main()
