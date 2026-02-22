class Event:
    def __init__(self, title, date):
        self.title = title
        self.date = date
    def show(self):
        print(f"""Name: {self.title}
date: {self.date}""")
    def get_type(self):
        print("event")

class Meeting(Event):
    def __init__(self, title, date, place):
        super().__init__(title, date)
        self.place = place
    def show(self):
        super().show()
        print(f"Place: {self.place}")
        print()
    def get_type(self):
        print("meeting")

meet = Meeting("conference", "24.02.2026", "Yakas Vulitsa")
meet.show()

class Training(Event):
    def __init__(self, title, date, coach):
        super().__init__(title, date)
        self.coach = coach
    def show(self):
        super().show()
        print(f"coach: {self.coach} :O)")
        print()
    def get_type(self):
        print("train")

train = Training("Jiu-jitsu", "16.02.2026", "Andrij")
train.show()

ev = Event("SCHOS", "Kolis")

l = [meet, train, ev]

for event in l:
    event.show()
for event in l:
    event.get_type()


class Notification:
    def __init__(self, message):
        self.message = message

    def send(self):
        print(f"Sending notification: {self.message}")


class EmailNotification(Notification):
    def send(self):
        print(f" Email: {self.message}")


class SMSNotification(Notification):
    def send(self):
        print(f" SMS: {self.message}")


class PushNotification(Notification):
    def send(self):
        print(f" Push: {self.message}")

notif = Notification("Yakes povidomlenna")
email = EmailNotification("Yakes inshe povidomlenna")
sms = SMSNotification("sche Yakes inshe povidomlenna")
push = PushNotification("takogo povidomlenna ne bulo ce inshe")


l2 = [notif, email, sms, push]

for ll in l2:
    ll.send()