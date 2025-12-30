🗂️ Task Management App

A command-line based Task Management Application built using Python, pandas, and scikit-learn.
This app helps users manage tasks efficiently by allowing them to add, remove, list, prioritize, and receive task recommendations.

🚀 This project was developed as part of an internship first task.

✨ Features

➕ Add new tasks with priority

🔤 Case-insensitive priority input (high, High, HIGH, etc.)

🗑️ Remove existing tasks

📋 View all tasks

🔝 Prioritize tasks (High → Medium → Low)

⭐ Recommend top high-priority tasks

💾 Persistent storage using CSV file


🛠️ Tech Stack

Python 3.x
pandas – Data handling & CSV operations
scikit-learn – Priority encoding & recommendation logic


📁 Project Structure
Task Management/
│── main.py
│── tasks.csv
│── requirements.txt
│── README.md
│── task_app/   # Virtual environment (optional)


📦 Installation
1️⃣ Clone or Download the Project
git clone <repository-url>
cd "Task Management"

2️⃣ (Optional) Create Virtual Environment
python -m venv task_app


Activate it:

Windows

task_app\Scripts\activate


Linux / macOS

source task_app/bin/activate

3️⃣ Install Dependencies
pip install -r requirements.txt

▶️ Usage

Run the application using:

python main.py


You will see the menu:

1. List Tasks
2. Add Task
3. Remove Task
4. Prioritize Tasks
5. Recommend Tasks
6. Exit

🧭 How It Works

Tasks are stored in a CSV file (tasks.csv)

User input is sanitized to handle extra spaces and case sensitivity

Tasks are prioritized using a predefined priority order

Recommendations are generated using label encoding from scikit-learn

🗂️ Sample tasks.csv
description,priority
Buy groceries,High
Complete project report,Medium
Exercise,Low


🧠 Recommendation Logic

The application uses LabelEncoder from scikit-learn to encode task priorities and recommend the top high-priority tasks.

🚀 Future Improvements

⏰ Add due dates and reminders

🏷️ Support custom priority levels

🖥️ GUI or web-based interface

📊 Task analytics and reports

👤 Author

Aainee Sinha
Internship Project – Task Management App

✅ Status

✔ Completed
✔ Tested
✔ Internship-ready


