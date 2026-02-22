class Student:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course
    def show_inf(self):
        print(f"""name: {self.name}
age: {self.age}
course: {self.course}""")
        print()
    def chg_course(self, new_course):
        self.course = new_course

class Task:
    def __init__(self, title):
        self.title = title
        self.completed = False
    def mark_done(self):
        self.completed = True

class Event:
    def __init__(self, title, date, description):
        self.title = title
        self.date = date
        self.description = description
    def chng_desc(self, new_desc):
        self.description = new_desc
    def show(self):
        print(f"""title: {self.title}
date: {self.date}
description: {self.description}""")
        print()

task_1 = Task("project")
task_2 = Task("experiment")
task_3 = Task("homework")
tasks = [task_1, task_2, task_3]

def list_through_tasks():
    for task in tasks:
        status = "[x]" if task.completed else "[ ]"
        print(f"{status} {task.title}")
    print()


stud_1 = Student("Jack", 16, "engineer")
stud_1.show_inf()
stud_1.chg_course("mathematic")
stud_1.show_inf()
stud_2 = Student("Den", 17, "medic")
stud_2.show_inf()

list_through_tasks()

task_1.mark_done()
task_2.mark_done()

list_through_tasks()

ev_1 = Event("meet", "21.02.2026", "Etiam a diam sit amet lorem dignissim venenatis. Nullam condimentum.")
ev_1.show()
ev_1.chng_desc("Duis dignissim nibh eu risus bibendum tincidunt et quis est. Pellentesque laoreet.")
ev_1.show()