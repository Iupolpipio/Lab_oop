from typing import Generic, TypeVar

T = TypeVar("T")


# ООП стиль

class Queue(Generic[T]):
    def __init__(self) -> None:
        self.queue: list[T] = []

    def enqueue(self, item: T) -> None:
        self.queue.append(item)

    def dequeue(self) -> T:
        return self.queue.pop(0)


class Stack(Generic[T]):
    def __init__(self) -> None:
        self.stack: list[T] = []

    def push(self, item: T) -> None:
        self.stack.append(item)

    def pop(self) -> T:
        return self.stack.pop()


# функциональный стиль

def enqueue(queue: list[T], item: T) -> list[T]:
    return queue + [item]


def dequeue(queue: list[T]) -> tuple[T, list[T]]:
    item = queue[0]
    return item, queue[1:]


def push(stack: list[T], item: T) -> list[T]:
    return stack + [item]


def pop(stack: list[T]) -> tuple[T, list[T]]:
    item = stack[-1]
    return item, stack[:-1]



if __name__ == "__main__":
    # ООП
    q: Queue[int] = Queue()
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    print("queue:", q.queue)
    print("удаляем:",q.dequeue())
    print("queue:", q.queue)

    s: Stack[str] = Stack()
    s.push("a")
    s.push("b")
    s.push("c")
    print("stack:", s.stack)
    print("удаляем:", s.pop())
    print("stack:", s.stack)

    # функциональный стиль
    print()
    q2: list[int] = []
    q2 = enqueue(q2, 1)
    q2 = enqueue(q2, 2)
    q2 = enqueue(q2, 3)
    print("queue:", q2)
    item, q2 = dequeue(q2)
    print("удаляем:", item)
    print("queue:", q2)

    s2: list[str] = []
    s2 = push(s2, "a")
    s2 = push(s2, "b")
    s2 = push(s2, "c")
    print("stack:", s2)
    top, s2 = pop(s2)
    print("удаляем:", top)
    print("stack:", s2)