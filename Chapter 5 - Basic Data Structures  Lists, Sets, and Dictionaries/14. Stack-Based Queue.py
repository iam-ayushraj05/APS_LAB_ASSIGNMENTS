class StackBasedQueue:
    def __init__(self):
        self._inbox = []
        self._outbox = []

    def enqueue(self, item):
        self._inbox.append(item)

    def dequeue(self):
        if not self._outbox:
            while self._inbox:
                self._outbox.append(self._inbox.pop())
        if not self._outbox:
            raise IndexError("Queue is empty")
        return self._outbox.pop()

    def is_empty(self):
        return len(self._inbox) == 0 and len(self._outbox) == 0


if __name__ == "__main__":
    q = StackBasedQueue()
    q.enqueue("First")
    q.enqueue("Second")
    q.enqueue("Third")
    print(q.dequeue())
    print(q.dequeue())
    print(q.dequeue())
