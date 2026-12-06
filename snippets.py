SNIPPETS = {
    "Python": [
        "def binary_search(arr, target):\n    low, high = 0, len(arr) - 1\n    while low <= high:\n        mid = (low + high) // 2\n        if arr[mid] == target:\n            return mid\n        elif arr[mid] < target:\n            low = mid + 1\n        else:\n            high = mid - 1\n    return -1",
        "squares = {x: x ** 2 for x in range(1, 11) if x % 2 == 0}\nprint(sorted(squares.items(), key=lambda item: item[1], reverse=True))",
        "with open('data.json', 'r', encoding='utf-8') as f:\n    records = [row.strip() for row in f if row.strip()]"
    ],
    "Git": [
        "git checkout -b feature/auth-flow\ngit add .\ngit commit -m \"Add token validation middleware\"\ngit push -u origin feature/auth-flow",
        "git log --oneline --graph --decorate -n 10\ngit diff HEAD~1 HEAD",
        "git fetch origin\ngit rebase origin/main\ngit status -s"
    ],
    "SQL": [
        "SELECT department, COUNT(*) AS emp_count, ROUND(AVG(salary), 2) AS avg_sal\nFROM employees\nWHERE active = 1\nGROUP BY department\nHAVING COUNT(*) > 5;",
        "SELECT u.name, o.order_date, o.total_amount\nFROM users u\nINNER JOIN orders o ON u.id = o.user_id\nWHERE o.total_amount >= 500\nORDER BY o.order_date DESC;"
    ],
    "CS Theory": [
        "A process is an instance of a program in execution, isolated in its own virtual address space and managed by the OS kernel via a Process Control Block.",
        "Deadlock requires four Coffman conditions simultaneously: mutual exclusion, hold and wait, no preemption, and circular wait."
    ]
}