class Task:
    def __init__(self, description, priority):
        self.description = description
        self.priority = priority


class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, description, priority):
        self.tasks.append(Task(description, priority))

    def show_tasks(self):
        for task in self.tasks:
            print(task.description, "-", task.priority)

    def get_high_prior_tasks(self, min_priority):
        result = []
        for task in self.tasks:
            if task.priority >= min_priority:
                result.append(task)
        return result


manager = TaskManager()
manager.add_task("Купить хлеб", 1)
manager.add_task("Сделать домашку", 10)
manager.add_task("Полить цветы", 5)

for task in manager.get_high_prior_tasks(5):
    print(task.description)
