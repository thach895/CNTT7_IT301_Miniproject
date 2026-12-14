"""Cấu trúc dữ liệu tự cài đặt cho VoltGo Station."""


class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class LinkedQueue:
    """Hàng đợi liên kết đơn: thêm cuối và lấy đầu đều O(1)."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        return self._size == 0

    def enqueue(self, value):
        node = Node(value)
        if self.is_empty():
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")
        value = self.head.value
        self.head = self.head.next
        self._size -= 1
        if self.head is None:
            self.tail = None
        return value

    def peek(self):
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def size(self):
        return self._size

    def to_list(self):
        result = []
        current = self.head
        while current is not None:
            result.append(current.value)
            current = current.next
        return result

    def roi_hang(self, value):
        """Xóa node đầu tiên có value; không dùng list/deque nội bộ."""
        previous = None
        current = self.head

        while current is not None:
            if current.value == value:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

                if current is self.tail:
                    self.tail = previous

                self._size -= 1
                if self._size == 0:
                    self.head = self.tail = None
                return True

            previous = current
            current = current.next

        return False


class LinkedStack:
    """Ngăn xếp liên kết đơn, head là đỉnh."""

    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        return self._size == 0

    def push(self, value):
        self.head = Node(value, self.head)
        self._size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        value = self.head.value
        self.head = self.head.next
        self._size -= 1
        return value

    def peek(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self.head.value

    def size(self):
        return self._size

    def clear(self):
        self.head = None
        self._size = 0
