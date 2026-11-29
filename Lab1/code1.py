QQQueue = [1,2,3]
QQQueue.append(1)
print(QQQueue)
QQQueue.pop(0)
print(QQQueue)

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
    q = Queue()
    q.enqueue(1)
    q.enqueue(2)
    print(q)
