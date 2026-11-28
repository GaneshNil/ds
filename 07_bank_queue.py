class Queue:
    def __init__(self):
        self.customers = []
        self.token = 1

    def enqueue(self, name):
        self.customers.append([self.token, name])
        print("Token:", self.token)
        self.token += 1

    def dequeue(self):
        if len(self.customers) == 0:
            print("Queue is empty")
        else:
            customer = self.customers.pop(0)
            print("Serving:", customer[0], customer[1])

    def display(self):
        if len(self.customers) == 0:
            print("Queue is empty")
        for customer in self.customers:
            print(customer[0], customer[1])

q = Queue()
while True:
    print("\n1.Enqueue 2.Dequeue 3.Display 0.Exit")
    c = input("Choice: ")
    if c == "1":
        q.enqueue(input("Customer name: "))
    elif c == "2":
        q.dequeue()
    elif c == "3":
        q.display()
    elif c == "0":
        break
    else:
        print("Invalid choice")
