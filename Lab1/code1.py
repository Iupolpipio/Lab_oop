QQQueue = [1,2,3]
QQQueue.append(1)
print(QQQueue)
QQQueue.pop(0)
print(QQQueue)

class QQueue:
    def __init__(self):
        self.queue = []
    def enqueue(self, x):
        self.queue.append(x)

if __name__ == "__main__":
    q = QQueue()
    q.enqueue(1)
    q.enqueue(2)
    print(q)
