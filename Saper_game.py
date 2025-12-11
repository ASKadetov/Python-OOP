from random import randint


class Cell:
    def __init__(self):
        self.__is_mine = self.__is_open = False
        self.__number = 0

    @property
    def is_mine(self):
        return self.__is_mine

    @is_mine.setter
    def is_mine(self, value):
        if not isinstance(value, bool):
            raise ValueError("недопустимое значение атрибута")
        self.__is_mine = value

    @property
    def is_open(self):
        return self.__is_open

    @is_open.setter
    def is_open(self, value):
        if not isinstance(value, bool):
            raise ValueError("недопустимое значение атрибута")
        self.__is_open = value

    @property
    def number(self):
        return self.__number

    @number.setter
    def number(self, value):
        if isinstance(value, int) and 0 <= value <= 8:
            self.__number = value
        else:
            raise ValueError("недопустимое значение атрибута")

    def __bool__(self):
        return not self.is_open


class GamePole:
    __instance = None

    def __new__(cls, *args, **kwargs):
        if not cls.__instance:
            cls.__instance = super().__new__(cls)
        return cls.__instance

    def __init__(self, N, M, total_mines):
        self.N, self.M = N, M
        self.total_mines = total_mines
        self.__pole_cells = list(list(Cell() for _ in range(M)) for _ in range(N))

    @property
    def pole(self):
        return self.__pole_cells

    def init_pole(self):

        mines = 0
        while mines < self.total_mines:
            i = randint(0, self.N - 1)
            j = randint(0, self.M - 1)
            if not self.pole[i][j].is_mine:
                self.pole[i][j].is_mine = True
                mines += 1

        indexes = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
        for i in range(self.N):
            for j in range(self.M):
                if not self.pole[i][j].is_mine:
                    mines_count = 0
                    for x, y in indexes:
                        ni, nj = i + x, j + y
                        if 0 <= ni < self.N and 0 <= nj < self.M:
                            if self.pole[ni][nj].is_mine:
                                mines_count += 1
                    self.pole[i][j].number = mines_count

    def open_cell(self, i, j):
        if 0 <= i < self.N and 0 <= j < self.M:
            self.pole[i][j].is_open = True
        else:
            raise IndexError('некорректные индексы i, j клетки игрового поля')

    def show_pole(self):
        for row in self.pole:
            print(' '.join(map(lambda x: '#' if not x.is_open else str(x.number) if not x.is_mine else '*', row)))