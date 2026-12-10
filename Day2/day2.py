class Node:
    def __init__(self, data: str, next: Node=None, prev: Node=None):
        self.data = data
        self.next = next
        self.prev = prev

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def add_head(self, data:str) -> None:
        node = Node(data)
        if self.head == None:
            self.head = node
            self.tail = node
        else:
            node.next = self.head
            node.prev = self.tail
            self.head = node

        self.size += 1

    def add_tail(self, data:str) -> None:
        node = Node(data)
        if self.tail == None:
            self.head = node
            self.tail = node

        else:
            self.tail.next = node
            node.prev = self.tail
            self.tail = node
            self.tail.next = self.head
            self.head.prev = self.tail

        self.size += 1

    def search(self, start:Node, target:str) -> tuple[Node, int]:
        distance_traveled = 1
        curr = start.next
        while curr.data != target:
            curr = curr.next
            distance_traveled += 1
        return (curr, distance_traveled)

    def search_furthest(self, start: Node, counts: dict[str, int]) -> tuple[Node, int]:
        distance = 5
        curr = start.prev

        while distance:
            if curr.data in counts:
                break
            distance -= 1
            curr = curr.prev

        return (curr, distance)



def build_input(waypoints: LinkedList, counts: dict[str, int]) -> str:
    to_return = ""

    curr = waypoints.head
    while counts:
        if curr.data in counts:
            to_return += curr.data*counts[curr.data]
            del counts[curr.data]
        curr = curr.prev

    return to_return





def part1_test(waypoints: LinkedList) -> None:
    test_input = "obbvb"
    curr = waypoints.head
    total = 0
    for letter in test_input:
        curr, distance_traveled = waypoints.search(curr, letter)
        print(f"traveled {distance_traveled} units")
        total += distance_traveled
    print(f"TOTAL UNITS TRAVELED FOR INPUT \"obbvb\": {total}\n")

def part1_test2(waypoints: LinkedList) -> None:
    test_input = "roygbv"
    curr = waypoints.head
    total = 0
    for letter in test_input:
        curr, distance_traveled = waypoints.search(curr, letter)
        print(f"traveled {distance_traveled} units")
        total += distance_traveled
    print(f"TOTAL UNITS TRAVELED FOR INPUT \"roygbv\": {total}\n")

def part1_test3(waypoints: LinkedList) -> None:
    test_input = "vbgyor"
    curr = waypoints.head
    total = 0
    for letter in test_input:
        curr, distance_traveled = waypoints.search(curr, letter)
        print(f"traveled {distance_traveled} units")
        total += distance_traveled
    print(f"TOTAL UNITS TRAVELED FOR INPUT \"vbgyor\": {total}\n")

def part1_test4(waypoints: LinkedList) -> None:
    test_input = "vvvvvv"
    curr = waypoints.head
    total = 0
    for letter in test_input:
        curr, distance_traveled = waypoints.search(curr, letter)
        print(f"traveled {distance_traveled} units")
        total += distance_traveled
    print(f"TOTAL UNITS TRAVELED FOR INPUT \"vvvvvv\": {total}\n")

def part1(waypoints: LinkedList, filepath: str) -> None:
    total = 0
    curr = waypoints.head
    with open(filepath, "r", encoding="utf-8") as file:
        while True:
            letter = file.read(1)
            if not letter:
                break
            curr, distance_traveled = waypoints.search(curr, letter)
            total += distance_traveled
            print(f"traveled {distance_traveled} units")
    file.close()
    print(f"TOTAL UNITS TRAVELED: {total}")

def part2_test(waypoints: LinkedList) -> None:
    test_input = "rybryb"
    counts = {}

    for letter in test_input:
        if letter in counts:
            counts[letter] += 1
        else:
            counts[letter] = 1

    test_input = build_input(waypoints, counts) 
    print(test_input)
    curr = waypoints.head
    total = 0
    for letter in test_input:
        curr, distance_traveled = waypoints.search(curr, letter)
        print(f"traveled {distance_traveled} units")
        total += distance_traveled
    print(f"TOTAL UNITS TRAVELED FOR INPUT \"{test_input}\": {total}\n")

    print(total)

def part2_test2(waypoints: LinkedList) -> None:
    test_input = "vrvbvg"
    counts = {}
    for letter in test_input:
        if letter in counts:
            counts[letter] += 1
        else:
            counts[letter] = 1

    test_input = build_input(waypoints, counts) 
    print(test_input)
    curr = waypoints.head
    total = 0
    for letter in test_input:
        curr, distance_traveled = waypoints.search(curr, letter)
        print(f"traveled {distance_traveled} units")
        total += distance_traveled
    print(f"TOTAL UNITS TRAVELED FOR INPUT \"{test_input}\": {total}\n")
    print(total)


def part2_test3(waypoints: LinkedList) -> None:
    test_input = "groovyyoyo"
    counts = {}
    for letter in test_input:
        if letter in counts:
            counts[letter] += 1
        else:
            counts[letter] = 1
    test_input = build_input(waypoints, counts) 
    print(test_input)
    curr = waypoints.head
    total = 0
    for letter in test_input:
        curr, distance_traveled = waypoints.search(curr, letter)
        print(f"traveled {distance_traveled} units")
        total += distance_traveled
    print(f"TOTAL UNITS TRAVELED FOR INPUT \"{test_input}\": {total}\n")
    print(total)

def part2_test4(waypoints: LinkedList) -> None:
    test_input = "roygbvroygbvroygbv"
    counts = {}
    for letter in test_input:
        if letter in counts:
            counts[letter] += 1
        else:
            counts[letter] = 1
    test_input = build_input(waypoints, counts) 
    print(test_input)
    curr = waypoints.head
    total = 0
    for letter in test_input:
        curr, distance_traveled = waypoints.search(curr, letter)
        print(f"traveled {distance_traveled} units")
        total += distance_traveled
    print(f"TOTAL UNITS TRAVELED FOR INPUT \"{test_input}\": {total}\n")
    print(total)



def part2(waypoints: LinkedList, filepath:str=None) -> None:


    with open(filepath,  "r", encoding="utf-8") as file:
        counts = {}
        while True:
            letter = file.read(1)
            if not letter:
                break
            if letter in counts:
                counts[letter] += 1
            else:
                counts[letter] = 1
        test_input = build_input(waypoints, counts) 
        # print(test_input)
        curr = waypoints.head
        total = 0
        for letter in test_input:
            curr, distance_traveled = waypoints.search(curr, letter)
            # print(f"traveled {distance_traveled} units")
            total += distance_traveled
        print(f"TOTAL UNITS TRAVELED FOR INPUT \"{test_input}\": {total}\n")
        print(total)
        




def main():
    waypoints = LinkedList()
    waypoints.add_head("r")
    waypoints.add_tail("o")
    waypoints.add_tail("y")
    waypoints.add_tail("g")
    waypoints.add_tail("b")
    waypoints.add_tail("v")
    # part1_test(waypoints)
    # part1_test2(waypoints)
    # part1_test3(waypoints)
    # part1_test4(waypoints)
    filepath = "Day2/Input.txt"
    # part1(waypoints, filepath)

    # part2_test(waypoints)
    # part2_test2(waypoints)
    # part2_test3(waypoints)
    # part2_test4(waypoints)
    part2(filepath=filepath, waypoints=waypoints)

    
if __name__ == "__main__":
    main()