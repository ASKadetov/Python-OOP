class StackObj:
    def __init__(self, data):
        self.__data = data
        self.__next = None

    @property
    def data(self):
        return self.__data

    @data.setter
    def data(self, data):
        self.__data = data

    @property
    def next(self):
        return self.__next

    @next.setter
    def next(self, obj):
        if isinstance(obj, StackObj) or obj is None:
            self.__next = obj


class Stack:
    def __init__(self):
        self.top = self.last = None
        self.__len = 0

    def push(self, obj):
        if isinstance(obj, StackObj):
            if self.top is None:
                self.top = obj
            else:
                self.last.next = obj
            self.last = obj
        self.__len += 1

    def pop(self):
        if self.top is None:
            return None

        current = self.top
        if current == self.last:
            self.top = None
            self.last = None
            return current

        while current.next != self.last:
            current = current.next

        popped_obj = self.last
        current.next = None
        self.last = current

        self.__len -= 1

        return popped_obj

    def get_data(self):
        res = []
        current = self.top
        while current:
            res.append(current.data)
            current = current.next
        return res

    def __check_indx(self, indx):
        if not isinstance(indx, int) or indx < 0 or indx >= self.__len:
            raise IndexError('неверный индекс')

    def __getitem__(self, indx):
        self.__check_indx(indx)

        counter = 0
        obj = self.top
        while counter < indx:
            obj = obj.next
            counter += 1

        return obj

    def __setitem__(self, indx, inserted_obj):
        self.__check_indx(indx)

        if indx == 0:
            inserted_obj.next = self.top.next
            self.top = inserted_obj
        else:
            counter = 0
            prev_obj = self.top
            while counter < indx - 1:
                prev_obj = prev_obj.next
                counter += 1

            del_obj = prev_obj.next
            inserted_obj.next = del_obj.next
            prev_obj.next = inserted_obj
            del_obj.next = None


st = Stack()
st.push(StackObj("obj11"))
st.push(StackObj("obj12"))
st.push(StackObj("obj13"))
st[1] = StackObj("obj2-new")