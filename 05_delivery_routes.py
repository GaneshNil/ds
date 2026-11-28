class Node:
    def __init__(self, route):
        self.route = route
        self.next = None

class RouteList:
    def __init__(self):
        self.tail = None

    def add(self, route):
        node = Node(route)
        if self.tail is None:
            node.next = node
        else:
            node.next = self.tail.next
            self.tail.next = node
        self.tail = node

    def remove(self, route):
        if self.tail is None:
            print("No routes")
            return
        prev = self.tail
        temp = self.tail.next
        while True:
            if temp.route == route:
                if temp == prev:
                    self.tail = None
                else:
                    prev.next = temp.next
                    if temp == self.tail:
                        self.tail = prev
                print("Route removed")
                return
            prev = temp
            temp = temp.next
            if temp == self.tail.next:
                break
        print("Route not found")

    def display(self):
        if self.tail is None:
            print("No routes")
            return
        temp = self.tail.next
        while True:
            print(temp.route, end=" -> ")
            temp = temp.next
            if temp == self.tail.next:
                break
        print(self.tail.next.route)

r = RouteList()
while True:
    print("\n1.Add 2.Remove 3.Display 0.Exit")
    c = input("Choice: ")
    if c == "1":
        r.add(input("Route: "))
    elif c == "2":
        r.remove(input("Route: "))
    elif c == "3":
        r.display()
    elif c == "0":
        break
    else:
        print("Invalid choice")
