class Node:
    def __init__(self, text):
        self.text = text
        self.prev = None
        self.next = None

class TextEditor:
    def __init__(self):
        self.head = None
        self.tail = None

    def insert(self, text):
        node = Node(text)
        if self.tail is None:
            self.head = node
            self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node

    def delete(self, text):
        temp = self.head
        while temp:
            if temp.text == text:
                if temp.prev:
                    temp.prev.next = temp.next
                else:
                    self.head = temp.next
                if temp.next:
                    temp.next.prev = temp.prev
                else:
                    self.tail = temp.prev
                print("Text deleted")
                return
            temp = temp.next
        print("Text not found")

    def search(self, text):
        temp = self.head
        pos = 1
        found = False
        while temp:
            if text in temp.text:
                print("Found at line", pos)
                found = True
            temp = temp.next
            pos += 1
        if not found:
            print("Text not found")

    def display(self, reverse=False):
        if reverse:
            temp = self.tail
        else:
            temp = self.head
        if not temp:
            print("Buffer is empty")
        while temp:
            print(temp.text)
            if reverse:
                temp = temp.prev
            else:
                temp = temp.next

editor = TextEditor()
while True:
    print("\n1.Insert line 2.Delete line 3.Display 4.Search 5.Reverse line order 0.Exit")
    c = input("Choice: ")
    if c == "1":
        editor.insert(input("Text: "))
    elif c == "2":
        editor.delete(input("Exact line: "))
    elif c == "3":
        editor.display()
    elif c == "4":
        editor.search(input("Search text: "))
    elif c == "5":
        editor.display(True)
    elif c == "0":
        break
    else:
        print("Invalid choice")
