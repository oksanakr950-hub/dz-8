from colorama import Fore, Back, Style, init

init(autoreset=True) # Скидувати стиль після кожного речення

print(Fore.MAGENTA + "Magenta") # Рожевий текст
print(Style.BRIGHT + Fore.BLUE + "Blue") # Яскравий блакитний текст
print(Back.GREEN + "Green") # Текст на зеленому фоні
