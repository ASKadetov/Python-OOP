import math


class Vertex:
    __slots__ = ('_links', )

    def __init__(self):
        self._links = []

    @property
    def links(self):
        return self._links


class Link:
    __slots__ = ('_v1', '_v2', '_dist')

    def __init__(self, v1, v2):
        self._v1, self._v2 = v1, v2
        self._dist = 1

    @property
    def v1(self):
        return self._v1

    @property
    def v2(self):
        return self._v2

    @property
    def dist(self):
        return self._dist

    @dist.setter
    def dist(self, value):
        if isinstance(value, (int, float)) and value > 0:
            self._dist = value

    def __eq__(self, other):
        if not isinstance(other, Link):
            return False
        return self.v1 in (other.v1, other.v2) and self.v2 in (other.v1, other.v2)


class LinkedGraph:
    __slots__ = ('_links', '_vertex')

    def __init__(self):
        self._links = []
        self._vertex = []

    def add_vertex(self, vertex):
        if not isinstance(vertex, Vertex):
            raise ValueError("Требуется передать объект класса Vertex")
        if vertex not in self._vertex:
            self._vertex.append(vertex)

    def add_link(self, link):
        if not isinstance(link, Link):
            raise ValueError("Требуется передать объект класса Link")
        if link not in self._links:
            v_1, v_2 = link.v1, link.v2
            self._links.append(link)
            self.add_vertex(v_1)
            self.add_vertex(v_2)
            v_1.links.append(link)
            v_2.links.append(link)

    def __len__(self):
        return len(self._vertex)

    def find_path(self, start_v, stop_v):
        """
        Находит кратчайший путь между вершинами с помощью алгоритма Дейкстры.

        :param start_v: cтартовая вершина
        :param stop_v: конечная вершина
        :return: Tuple[List[Vertex], List[Link], float]:
            - список вершин пути
            - список ребер пути
            - общий вес пути
        """
        weight_dict = {v: math.inf for v in self._vertex} # словарь для весов путей
        path_dict = {v: [[start_v], []] for v in self._vertex} # словарь для вершин и связей
        vertex_dec = self._vertex[:]  # список непройденных вершин
        reached = set() # проиденные вершины

        current = start_v
        weight_dict[start_v] = 0

        # Пока все вершины не пройдены
        while vertex_dec:
            weight, path, links = weight_dict[current], path_dict[current][0], path_dict[current][1]

            # Проходимся по всем связям рассматриваемой вершины
            for link in current.links:
                dest_v = link.v1 if link.v1 != current else link.v2

                if dest_v in reached:
                    continue

                if weight + link.dist < weight_dict[dest_v]:
                    weight_dict[dest_v] = weight + link.dist
                    path_dict[dest_v][0] = path + [dest_v]
                    path_dict[dest_v][1] = links + [link]

            if current == stop_v:
                return path_dict[current][0], path_dict[current][1], weight_dict[current]

            reached.add(current)
            vertex_dec.remove(current)

            # Выбираем вершину из непройденных с наименьгим значением, если список непустой
            if vertex_dec:
                min_weight = math.inf
                current = None
                for v in vertex_dec:
                    if weight_dict[v] < min_weight:
                        min_weight = weight_dict[v]
                        current = v

            # Если остались только непройденные вершины с бесконечным весом пути, то значит нет пути
            if current is None:
                return "Невозможно построить путь между данными вершинами"

        return path_dict[stop_v][0], path_dict[stop_v][1], weight_dict[stop_v]


class Station(Vertex):
    __slots__ = ('_name',)

    def __init__(self, name):
        super().__init__()
        self._name = name

    def __repr__(self):
        return self._name


class LinkMetro(Link):
    __slots__ = ()

    def __init__(self, v1, v2, dist):
        super().__init__(v1, v2)
        self._dist = dist

    def __repr__(self):
        return f"{self.v1} - {self.v2}"


# ======== Демонстрация работы класса ===========
map_metro = LinkedGraph()
v1 = Station("Сретенский бульвар")
v2 = Station("Тургеневская")
v3 = Station("Чистые пруды")
v4 = Station("Лубянка")
v5 = Station("Кузнецкий мост")
v6 = Station("Китай-город 1")
v7 = Station("Китай-город 2")

map_metro.add_link(LinkMetro(v1, v2, 1))
map_metro.add_link(LinkMetro(v2, v3, 1))
map_metro.add_link(LinkMetro(v1, v3, 1))
map_metro.add_link(LinkMetro(v4, v5, 1))
map_metro.add_link(LinkMetro(v6, v7, 1))
map_metro.add_link(LinkMetro(v2, v7, 5))
map_metro.add_link(LinkMetro(v3, v4, 3))
map_metro.add_link(LinkMetro(v5, v6, 3))

path = map_metro.find_path(v1, v7)
print(path)
