import time
import random
import sys
import webbrowser
from pygame import mixer

commands = 0

def n():
  mixer.init()
  mixer.music.load('files\launch-sound.mp3')
  mixer.music.play()

randoms = ["FOG", "PASHA"]
randoms3 = random.choice(randoms)

def print_in_square(text):
    width = len(text) + 4 
    print("-" * width)
    print("| " + text + " |")
    print("-" * width)

print_in_square("TERMINAL 1.0")
n()
time.sleep(1)
print_in_square("Напишите команду")
while True:
    command = input()
    if command == "QUIT":
        sys.exit()
    elif command == "INFO":
        commands += 1
        print_in_square("Информация о проекте:")
        time.sleep(2)
        print_in_square("INFO:" \
        "                Version 1.0" \
        "                Автор: Павел Миронов" \
        "                TG канал разработчика PashOK programming")
        print(f"Введено комманд за эти минуты: {commands}")
    elif command == "TG":
        commands += 1
        webbrowser.open("t.me/pashOKprogramming")
        print_in_square("Открыт тг канал разработчика!")
        print(f"Введено комманд за эти минуты: {commands}")
    elif command == "":
        print("Вы не ввели комманду!")
    elif command == "$start_message()":
        commands += 1
        print("Напишите нужное слово или текст")
        inp = input()
        print(inp)
        print(f"Введено комманд за эти минуты: {commands}")
    elif command == "$VERSION":
        commands += 1
        print_in_square("Ищем новые обновления для вас..")
        time.sleep(3)
        print_in_square("Новые обновления не найдены!")
        print(f"Введено комманд за эти минуты: {commands}")
    elif command == "NUM$$":
     try:
         num = int(input())
     except ValueError:
         print_in_square("Вы ввели букву, выход через 3 секунды")
     print(num)
     commands += 1
     print(f"Введено комманд за эти минуты: {commands}")
    elif command == "$sleeping":
        commands += 1
        time.sleep(5)
        print_in_square("5 секунд прошло")
        print(f"ведено комманд за эти минуты: {commands}")
    elif command == f"{randoms3}":
        commands += 1
        print("Вы ввели секретную команду!!!!")
        print(f"Введено комманд за эти минуты: {commands}")
    else:
        print("Введена неверная комманда!")