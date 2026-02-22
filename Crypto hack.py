import time as t
import sys

USD = float(0)

MinerLvl = int(3)
HackLvl = int(1)
SafetyLvl = int(1)

def Hacked(USD):
    pass

def Mining(x):
    global USD
    USD += 0.000023*x*x*0.5

# while True:
#     Mining(MinerLvl)
#     print(round(USD, 7))



from rich.live import Live
from rich.table import Table

table = Table()
table.add_column("Стан")

with Live(table, refresh_per_second=4) as live:
    for i in range(10):
        table.rows = []
        table.add_row(f"Рядок 1: {i}")
        table.add_row(f"Рядок 2: {10 - i}")
        live.update(table)
        t.sleep(1)