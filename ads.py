class CustomArrayList:
    def __init__(self):
        self.capacity = 10
        self.data = [None] * self.capacity
        self.length = 0

    def add(self, value):
        if self.length == self.capacity:
            self._resize()
        self.data[self.length] = value
        self.length += 1

    def insert(self, index, value):
        if index < 0 or index > self.length:
            raise IndexError("Index out of range")

        if self.length == self.capacity:
            self._resize()

        for i in range(self.length, index, -1):
            self.data[i] = self.data[i - 1]

        self.data[index] = value
        self.length += 1

    def remove(self, index):
        if index < 0 or index >= self.length:
            raise IndexError("Index out of range")

        removed = self.data[index]

        for i in range(index, self.length - 1):
            self.data[i] = self.data[i + 1]

        self.data[self.length - 1] = None
        self.length -= 1
        return removed

    def get(self, index):
        if index < 0 or index >= self.length:
            raise IndexError("Index out of range")
        return self.data[index]

    def set(self, index, value):
        if index < 0 or index >= self.length:
            raise IndexError("Index out of range")
        self.data[index] = value

    def size(self):
        return self.length

    def is_empty(self):
        return self.length == 0

    def _resize(self):
        self.capacity *= 2
        new_data = [None] * self.capacity

        for i in range(self.length):
            new_data[i] = self.data[i]

        self.data = new_data

    def display(self):
        for i in range(self.length):
            print(self.data[i])
        print()

    # Linear Search
    def linear_search(self, target):
        for i in range(self.length):
            if self.data[i] == target:
                return i
        return -1

    # Bubble Sort
    def bubble_sort(self, compare):
        for i in range(self.length):
            swapped = False

            for j in range(0, self.length - i - 1):
                if compare(self.data[j], self.data[j + 1]) > 0:
                    self.data[j], self.data[j + 1] = self.data[j + 1], self.data[j]
                    swapped = True

            if not swapped:
                break

    # Heap Sort
    def heap_sort(self, compare):
        n = self.length

        for i in range(n // 2 - 1, -1, -1):
            self._heapify(n, i, compare)

        for i in range(n - 1, 0, -1):
            self.data[0], self.data[i] = self.data[i], self.data[0]
            self._heapify(i, 0, compare)

    def _heapify(self, n, i, compare):
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2

        if left < n and compare(self.data[left], self.data[largest]) > 0:
            largest = left

        if right < n and compare(self.data[right], self.data[largest]) > 0:
            largest = right

        if largest != i:
            self.data[i], self.data[largest] = self.data[largest], self.data[i]
            self._heapify(n, largest, compare)


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class CustomLinkedList:
    def __init__(self):
        self.head = None
        self.length = 0

    def add(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head

            while current.next is not None:
                current = current.next

            current.next = new_node

        self.length += 1

    def insert(self, index, value):
        if index < 0 or index > self.length:
            raise IndexError("Index out of range")

        new_node = Node(value)

        if index == 0:
            new_node.next = self.head
            self.head = new_node
        else:
            current = self.head

            for _ in range(index - 1):
                current = current.next

            new_node.next = current.next
            current.next = new_node

        self.length += 1

    def remove(self, index):
        if index < 0 or index >= self.length:
            raise IndexError("Index out of range")

        if index == 0:
            removed = self.head.value
            self.head = self.head.next
        else:
            current = self.head

            for _ in range(index - 1):
                current = current.next

            removed = current.next.value
            current.next = current.next.next

        self.length -= 1
        return removed

    def size(self):
        return self.length

    def is_empty(self):
        return self.length == 0

    def traverse(self):
        current = self.head

        while current is not None:
            print(current.value)
            current = current.next

        print()

    # Linear Search
    def linear_search(self, target):
        current = self.head
        index = 0

        while current is not None:
            if current.value == target:
                return index

            current = current.next
            index += 1

        return -1

    # Merge Sort
    def merge_sort(self, compare):
        self.head = self._merge_sort(self.head, compare)

    def _merge_sort(self, head, compare):
        if head is None or head.next is None:
            return head

        middle = self._get_middle(head)
        second_half = middle.next
        middle.next = None

        left = self._merge_sort(head, compare)
        right = self._merge_sort(second_half, compare)

        return self._merge(left, right, compare)

    def _merge(self, left, right, compare):
        if left is None:
            return right

        if right is None:
            return left

        if compare(left.value, right.value) <= 0:
            result = left
            result.next = self._merge(left.next, right, compare)
        else:
            result = right
            result.next = self._merge(left, right.next, compare)

        return result

    def _get_middle(self, head):
        slow = head
        fast = head.next

        while fast is not None:
            fast = fast.next

            if fast is not None:
                slow = slow.next
                fast = fast.next

        return slow

    # Quick Sort
    def quick_sort(self, compare):
        self.head = self._quick_sort(self.head, compare)

    def _quick_sort(self, head, compare):
        if head is None or head.next is None:
            return head

        pivot = head
        current = head.next
        pivot.next = None

        less_head = less_tail = None
        equal_head = equal_tail = pivot
        greater_head = greater_tail = None

        while current is not None:
            next_node = current.next
            current.next = None

            result = compare(current.value, pivot.value)

            if result < 0:
                less_head, less_tail = self._append_node(less_head, less_tail, current)
            elif result == 0:
                equal_head, equal_tail = self._append_node(equal_head, equal_tail, current)
            else:
                greater_head, greater_tail = self._append_node(greater_head, greater_tail, current)

            current = next_node

        less_head = self._quick_sort(less_head, compare)
        greater_head = self._quick_sort(greater_head, compare)

        return self._connect_lists(less_head, equal_head, greater_head)

    def _append_node(self, head, tail, node):
        if head is None:
            head = node
            tail = node
        else:
            tail.next = node
            tail = node

        return head, tail

    def _get_tail(self, head):
        if head is None:
            return None

        current = head

        while current.next is not None:
            current = current.next

        return current

    def _connect_lists(self, less, equal, greater):
        new_head = None
        new_tail = None

        for part in [less, equal, greater]:
            if part is not None:
                if new_head is None:
                    new_head = part
                    new_tail = self._get_tail(part)
                else:
                    new_tail.next = part
                    new_tail = self._get_tail(part)

        return new_head

    # Binary Search
    def binary_search(self, target, compare):
        left = 0
        right = self.length - 1

        while left <= right:
            mid = (left + right) // 2
            mid_value = self._get_by_index(mid)

            result = compare(mid_value, target)

            if result == 0:
                return mid
            elif result < 0:
                left = mid + 1
            else:
                right = mid - 1

        return -1

    def _get_by_index(self, index):
        current = self.head

        for _ in range(index):
            current = current.next

        return current.value


class Student:
    def __init__(self, name, last_name, birthday, group, gpa):
        self.name = name
        self.last_name = last_name
        self.birthday = birthday
        self.group = group
        self.gpa = gpa

    def __str__(self):
        return f"{self.name} {self.last_name}, Birthday: {self.birthday}, Group: {self.group}, GPA: {self.gpa}"


# Comparators

def compare_numbers(a, b):
    return a - b


def compare_by_gpa(a, b):
    if a.gpa > b.gpa:
        return 1
    elif a.gpa < b.gpa:
        return -1
    return 0


def compare_by_age(a, b):
    # Ертерек туған адам үлкен болады
    if a.birthday > b.birthday:
        return 1
    elif a.birthday < b.birthday:
        return -1
    return 0


def compare_by_full_name(a, b):
    full_name_a = a.name + " " + a.last_name
    full_name_b = b.name + " " + b.last_name

    if full_name_a > full_name_b:
        return 1
    elif full_name_a < full_name_b:
        return -1
    return 0


# Main demonstration

if __name__ == "__main__":
    print("===== CUSTOM ARRAYLIST TEST =====")

    array_list = CustomArrayList()
    array_list.add(45)
    array_list.add(12)
    array_list.add(78)
    array_list.add(3)
    array_list.add(25)

    print("Original ArrayList:")
    array_list.display()

    print("Linear Search 78:")
    print(array_list.linear_search(78))

    print("Bubble Sort ArrayList:")
    array_list.bubble_sort(compare_numbers)
    array_list.display()

    array_list2 = CustomArrayList()
    array_list2.add(90)
    array_list2.add(11)
    array_list2.add(43)
    array_list2.add(5)
    array_list2.add(29)

    print("Heap Sort ArrayList:")
    array_list2.heap_sort(compare_numbers)
    array_list2.display()

    print("===== CUSTOM LINKEDLIST TEST =====")

    linked_list = CustomLinkedList()
    linked_list.add(40)
    linked_list.add(10)
    linked_list.add(70)
    linked_list.add(20)
    linked_list.add(50)

    print("Original LinkedList:")
    linked_list.traverse()

    print("Linear Search 70:")
    print(linked_list.linear_search(70))

    print("Merge Sort LinkedList:")
    linked_list.merge_sort(compare_numbers)
    linked_list.traverse()

    print("Binary Search 50:")
    print(linked_list.binary_search(50, compare_numbers))

    linked_list2 = CustomLinkedList()
    linked_list2.add(33)
    linked_list2.add(9)
    linked_list2.add(81)
    linked_list2.add(15)
    linked_list2.add(27)

    print("Quick Sort LinkedList:")
    linked_list2.quick_sort(compare_numbers)
    linked_list2.traverse()

    print("===== STUDENT SORTING TEST =====")

    students_by_gpa = CustomArrayList()
    students_by_gpa.add(Student("Ali", "Samatov", "2004-05-12", "SE-2310", 3.4))
    students_by_gpa.add(Student("Dana", "Akimova", "2003-02-20", "SE-2310", 3.9))
    students_by_gpa.add(Student("Nursultan", "Bekov", "2005-09-01", "SE-2310", 3.1))
    students_by_gpa.add(Student("Aigerim", "Tuleuova", "2004-01-15", "SE-2310", 3.7))

    print("Students sorted by GPA using ArrayList Bubble Sort:")
    students_by_gpa.bubble_sort(compare_by_gpa)
    students_by_gpa.display()

    students_by_age = CustomLinkedList()
    students_by_age.add(Student("Ali", "Samatov", "2004-05-12", "SE-2310", 3.4))
    students_by_age.add(Student("Dana", "Akimova", "2003-02-20", "SE-2310", 3.9))
    students_by_age.add(Student("Nursultan", "Bekov", "2005-09-01", "SE-2310", 3.1))
    students_by_age.add(Student("Aigerim", "Tuleuova", "2004-01-15", "SE-2310", 3.7))

    print("Students sorted by Age using LinkedList Merge Sort:")
    students_by_age.merge_sort(compare_by_age)
    students_by_age.traverse()

    students_by_name = CustomLinkedList()
    students_by_name.add(Student("Ali", "Samatov", "2004-05-12", "SE-2310", 3.4))
    students_by_name.add(Student("Dana", "Akimova", "2003-02-20", "SE-2310", 3.9))
    students_by_name.add(Student("Nursultan", "Bekov", "2005-09-01", "SE-2310", 3.1))
    students_by_name.add(Student("Aigerim", "Tuleuova", "2004-01-15", "SE-2310", 3.7))

    print("Students sorted by Full Name using LinkedList Quick Sort:")
    students_by_name.quick_sort(compare_by_full_name)
    students_by_name.traverse()
