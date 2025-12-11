import random


class Cell:
    def __init__(self, value=0):
        self.value = value

    def __bool__(self):
        return self.value == 0


class TicTacToe:
    FREE_CELL = 0
    HUMAN_X = 1
    COMPUTER_O = 2
    # d = {0: '*', 1: 'X', 2: '0'}
    d = {0: u'\u2b1c', 1: u'\u274c', 2: u'\u2b55'}

    def __init__(self):
        self.pole = tuple(tuple(Cell() for _ in range(3)) for _ in range(3))
        self._is_human_win = self._is_computer_win = self._is_draw = False

    @staticmethod
    def __check_indexes(i, j):
        if not 0 <= i <= 2 or not 0 <= j <= 2 or not isinstance(i, int) or not isinstance(j, int):
            raise IndexError('некорректно указанные индексы')

    def __getitem__(self, indexes):
        i, j = indexes
        self.__check_indexes(i, j)
        return self.pole[i][j].value

    def __setitem__(self, indexes, value):
        i, j = indexes
        self.__check_indexes(i, j)
        if self.pole[i][j]:
            self.pole[i][j].value = value
        self._update_game_state()

    def _update_game_state(self):
        self._is_human_win = False
        self._is_computer_win = False

        # Проверяем победу человека
        for i in range(3):
            # Проверка строк
            if all(self.pole[i][j].value == self.HUMAN_X for j in range(3)):
                self._is_human_win = True
                return
            # Проверка столбцов
            if all(self.pole[j][i].value == self.HUMAN_X for j in range(3)):
                self._is_human_win = True
                return

        # Проверка диагоналей
        if all(self.pole[i][i].value == self.HUMAN_X for i in range(3)):
            self._is_human_win = True
            return
        if all(self.pole[i][2 - i].value == self.HUMAN_X for i in range(3)):
            self._is_human_win = True
            return

        # Проверяем победу компьютера
        for i in range(3):
            # Проверка строк
            if all(self.pole[i][j].value == self.COMPUTER_O for j in range(3)):
                self._is_computer_win = True
                return
            # Проверка столбцов
            if all(self.pole[j][i].value == self.COMPUTER_O for j in range(3)):
                self._is_computer_win = True
                return

        # Проверка диагоналей
        if all(self.pole[i][i].value == self.COMPUTER_O for i in range(3)):
            self._is_computer_win = True
            return
        if all(self.pole[i][2 - i].value == self.COMPUTER_O for i in range(3)):
            self._is_computer_win = True
            return

    def init(self):
        self.__init__()

    def show(self):
        for row in self.pole:
            print(*[self.d[el.value] for el in row], end='\n')
        print()

    def __get_free_idxs(self):
        return [(i, j) for i in range(3) for j in range(3) if self.pole[i][j]]

    def human_go(self):
        while True:
            try:
                i, j = map(int, input("Введите координаты (i j): ").split())
                if (i, j) in self.__get_free_idxs():
                    self[i, j] = self.HUMAN_X
                    break
                else:
                    print("Клетка занята или неверные координаты!")
            except (ValueError, IndexError):
                print("Введите два числа от 0 до 2 через пробел!")

    def computer_go(self):
        free_cells = self.__get_free_idxs()
        if free_cells:
            i, j = random.choice(free_cells)
            self[i, j] = self.COMPUTER_O
            print(f"Компьютер пошел: {i}, {j}")

    @property
    def is_human_win(self):
        return self._is_human_win

    @property
    def is_computer_win(self):
        return self._is_computer_win

    @property
    def is_draw(self):
        return not self.__get_free_idxs() and not self.is_human_win and not self.is_computer_win

    def __bool__(self):
        return not self.is_computer_win and not self.is_human_win and bool(self.__get_free_idxs())


game = TicTacToe()
game.init()
step_game = 0
while game:
    game.show()

    if step_game % 2 == 0:
        game.human_go()
    else:
        game.computer_go()

    step_game += 1


game.show()

if game.is_human_win:
    print("Поздравляем! Вы победили!")
elif game.is_computer_win:
    print("Все получится, со временем")
else:
    print("Ничья.")
