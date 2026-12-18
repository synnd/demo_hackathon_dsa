"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng máy chờ kiểm tra của cửa hàng PhoneDoc.

Máy đến trước được kiểm tra trước. Mỗi phần tử trong hàng là mã bảo hành (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Trả về giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. Trả về list các giá trị từ đầu đến cuối hàng."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        """Thêm value vào cuối hàng trong O(1)."""
        # HOAN_THIEN - đã sửa
        new_node = Node(value)

        if self.is_empty():
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        self._size += 1

    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng trong O(1)."""
        # HOAN_THIEN - đã tối ưu
        removed_value = self.peek()
        self.head = self.head.next
        self._size -= 1

        if self.head is None:
            self.tail = None

        return removed_value

    def size(self):
        """Trả về số phần tử trong hàng, O(1)."""
        # HOAN_THIEN - đã sửa
        return self._size

    def roi_hang(self, value):
        """PHA 2 (Mục 4.6). Máy có mã bảo hành value rời hàng: bỏ node đầu tiên có giá trị value.
        Có thì trả True, không có thì trả False và hàng giữ nguyên."""
        # PHA_2 - đã hoàn thiện
        current = self.head
        prev = None

        while current is not None:
            if current.value == value:

                # Xóa máy ở đầu hàng
                if prev is None:
                    self.head = current.next
                else:
                    # Xóa máy ở giữa hoặc cuối hàng
                    prev.next = current.next

                # Cập nhật tail nếu xóa máy cuối
                if current is self.tail:
                    self.tail = prev

                self._size -= 1
                return True

            prev = current
            current = current.next

        return False