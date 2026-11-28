class Node:
    def __init__(self, title, artist):
        self.title = title
        self.artist = artist
        self.next = None

class Playlist:
    def __init__(self):
        self.head = None

    def add(self, title, artist):
        node = Node(title, artist)
        if self.head is None:
            self.head = node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = node

    def remove(self, title):
        prev = None
        temp = self.head
        while temp:
            if temp.title == title:
                if prev is None:
                    self.head = temp.next
                else:
                    prev.next = temp.next
                print("Song removed")
                return
            prev = temp
            temp = temp.next
        print("Song not found")

    def display(self):
        temp = self.head
        if not temp:
            print("Playlist is empty")
        while temp:
            print(temp.title, "-", temp.artist)
            temp = temp.next

    def play(self, title):
        temp = self.head
        while temp:
            if temp.title == title:
                print("Now playing:", temp.title, "-", temp.artist)
                return
            temp = temp.next
        print("Song not found")

p = Playlist()
while True:
    print("\n1.Add 2.Remove 3.Display 4.Play 0.Exit")
    choice = input("Choice: ")
    if choice == "1":
        p.add(input("Title: "), input("Artist: "))
    elif choice == "2":
        p.remove(input("Title: "))
    elif choice == "3":
        p.display()
    elif choice == "4":
        p.play(input("Title: "))
    elif choice == "0":
        break
    else:
        print("Invalid choice")
