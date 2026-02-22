class Event:
    def __init__(self, title, date):
        self.title = title
        self.date = date
    def show(self):
        print(f"""
                Title : {self.title}
                Date : {self.date}""")
    def get_info(self):
        return f"""
                Title : {self.title}
                Date : {self.date}"""

class Training(Event):
    def __init__(self, title, date, coach):
        super().__init__(title, date)
        self.coach = coach
    def show(self):
        print(f"""
                Title : {self.title}
                Date : {self.date}
                Coach : {self.coach}""")
    def get_info(self):
        return f"""
                Title : {self.title}
                Date : {self.date}
                Coach : {self.coach}"""

class Birthday(Event):
    def __init__(self, title, date, birthday_person):
        super().__init__(title, date)
        self.birthday_person = birthday_person
    def show(self):
        print(f"""
                Title : {self.title}
                Date : {self.date}
                Birthday person : {self.birthday_person}""")
    def get_info(self):
        return f"""
                Title : {self.title}
                Date : {self.date}
                Birthday person : {self.birthday_person}"""

class OnlineEvent(Event):
    def __init__(self, title, date, link):
        super().__init__(title, date)
        self.link = link

    def show(self):
        print(f"""
                Online Event : {self.title}
                Date : {self.date}
                Link : {self.link}""")
    def get_info(self):
        return f"""
                Online Event : {self.title}
                Date : {self.date}
                Link : {self.link}"""

trng1 = Training("Schos", "Kolis", "Htos")
brth1 = Birthday("U kohos", "25.02.2026", "Tuna")
brth2 = Birthday("Mae buti cikavo", "23.02.2027", "Taras")
trng2 = Training("Schos nove", "222.02.2025", "Poman")

l = [trng1, brth1, brth2, trng2]

for i in l:
    i.show()

for i in l:
    i.get_info()

onle1 = OnlineEvent("Schos", "Kolis", "https://m.youtube.com/watch?v=dQw4w9WgXcQ")
onle2 = OnlineEvent("U kohos", "25.02.2026", "https://youtu.be/dQw4w9WgXcQ")
brth22 = Birthday("Mae buti cikavo", "23.02.2027", "Taras")
trng22 = Training("Schos nove", "222.02.2025", "Poman")

l2 = [onle1, onle2, brth22, trng22]

for i in l2:
    i.show()

for i in l2:
    i.get_info()