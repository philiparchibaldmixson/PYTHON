# UML Diagram:
# ┌─────────────────────┐
# │        list         │
# │─────────────────────│
# │ (built-in methods)  │
# └─────────────────────┘
#           ▲
#           │ extends
# ┌─────────────────────┐
# │        Stack        │
# │─────────────────────│
# │ + push(e): None     │
# │ + pop(): object     │  (inherited from list)
# │ + peek(): object    │
# │ + isEmpty(): bool   │
# │ + getSize(): int    │
# └─────────────────────┘

class Stack(list):
    def push(self, e):
        self.append(e)

    def peek(self):
        return self[-1]

    def isEmpty(self):
        return len(self) == 0

    def getSize(self):
        return len(self)


stack = Stack()
for i in range(5):
    stack.push(input(f"Enter string {i + 1}: "))

print("Strings in reverse order:")
while not stack.isEmpty():
    print(stack.pop())
