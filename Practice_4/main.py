import random

class Manager:
    def __init__(self):
        print('Добро пожаловать в игру "Угадай число"')
        self.add_player()
        self.add_bot()
        print('Введите число шагов для угадывания числа:')
        self._K = int(input())
        self.__bot.choose_data()
        self.__human_num_steps = 0
        self.__bot_num_steps = 0
        self.bot_interval = self.__bot.get_interval()
        self.human_interval = self.__player.get_interval()
        self.human_number = self.__player.get_number()
        self.bot_number = self.__bot.get_number()

        
    def add_player(self):
        self.__player = Player()
    
    def add_bot(self):
        self.__bot = Bot()
    
    def game(self):
        i = 0
        human_last_guess = 0
        bot_last_guess = 0
        while (self.__human_num_steps < self._K and self.__bot_num_steps < self._K):
            i += 1
            print()
            print(f'Шаг {i}:')
            print('Очередь игрока:')
            self.__human_num_steps += 1
            print(f'Текущий интервал числа бота: {self.bot_interval}')
            print('Делайте вашу догадку:')
            human_last_guess = int(input())
            if (human_last_guess == self.__bot.get_number()):
                print('Вы угадали! Победа!')
                break
            elif (human_last_guess < self.__bot.get_number()):
                print('Вы не угадали! Ваше число меньше загаданного')
                self.bot_interval[0] = human_last_guess
            elif (human_last_guess > self.__bot.get_number()):
                print('Вы не угадали! Ваше число больше загаданного')
                self.bot_interval[1] = human_last_guess
            
            print('Очередь бота:')
            self.human_interval, bot_last_guess = self.__bot.guess_number(self.human_interval)
            if (self.human_interval[0] == self.human_interval[1]):
                break
            else:
                self.__bot_num_steps += 1
        if not (self.__human_num_steps <= self._K and self.__bot_num_steps <= self._K):
            print(123)
        else:
            delta_human = abs(human_last_guess - self.__bot.get_number())
            delta_bot = abs(bot_last_guess - self.__player.get_number())
            if (delta_human < delta_bot):
                print('Человек победил!')
            else:
                print('Бот победил!')
            
        
class Player:
    def __init__(self):
        self.interval = [0, 0]
        print('Введите интервал:')
        a, b = map(int, input().split())
        self.__interval = [min(a, b), max(a, b)]
        print('Введите число для угадывания (в рамках интервала):')
        self.__number = int(input())
        
    def get_interval(self):
        return self.__interval
    
    def get_number(self):
        return self.__number
    
        

class Bot:
    def __init__(self):
        self.__interval = [0, 0]
        self.__number = 0    
        self.__other_interval = [0, 0]

    def choose_data(self):
        a, b = random.randint(1, 1000), random.randint(1, 1000)
        a, b = min(a, b), max(a, b)
        self.__interval = [a, b]
        self.__number = random.randint(a, b)

    def get_interval(self):
        return self.__interval

    def get_number(self):
        return self.__number

    def guess_number(self, interval):
        a, b = interval[0], interval[1]
        N = 0
        if (b - a <= 1):
            print(f'Число равно {a}?')
            ans = input()
            if (ans == 'Да'):
                N = a
                print(f'Ваше число: {N}')
                return [N, N], N
            elif (ans == 'Нет'):
                print(f'Число равно {b}?')
                ans = input()
                if (ans == 'Да'):
                    N = b
                    end = 1
            else:
                print('Ошибка')
        else:
            N = (b + a) // 2
            print(f'Число равно {N}?')
            ans = input()
            if (ans == 'Да'):
                print(f'Ваше число: {N}')
                return [N, N], N
            elif (ans == 'Нет'):
                print(f'Число меньше {N}?')
                ans = input()
                if (ans == 'Да'):
                    b = N
                elif (ans == 'Нет'):
                    a = N
                else:
                    print('Ошибка')
            else:
                print('Ошибка')
        return [a, b], N
                


man = Manager()
man.game()