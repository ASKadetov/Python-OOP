class StackObj:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = self.last = None
        self.__len = 0

    def __len__(self):
        return self.__len

    def push_back(self, obj):
        if isinstance(obj, StackObj):
            if self.top is None:
                self.top = obj
            else:
                self.last.next = obj
            self.last = obj
            self.__len += 1

    def push_front(self, obj):
        if isinstance(obj, StackObj):
            if self.top is None:
                self.last = obj
            else:
                obj.next = self.top
            self.top = obj
            self.__len += 1

    def __check_indx(self, indx):
        if not isinstance(indx, int) or indx < 0 or indx > self.__len:
            raise IndexError('неверный индекс')

    def __getitem__(self, indx):
        self.__check_indx(indx)
        counter = 0
        obj = self.top
        while counter < indx:
            obj = obj.next
            counter += 1
        return obj.data

    def __setitem__(self, indx, data):
        self.__check_indx(indx)
        if indx == 0:
            self.top.data = data
        else:
            counter = 0
            obj = self.top
            while counter < indx:
                obj = obj.next
                counter += 1
            obj.data = data

    def __iter__(self):
        cur_obj = self.top
        for i in range(len(self)):
            cur_obj = cur_obj if i == 0 else cur_obj.next
            yield cur_obj


st = Stack()
st.push_back(StackObj("1"))
st.push_front(StackObj("2"))