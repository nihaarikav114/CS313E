#  File: Josephus.py
#  Student Name: Nihaarika Vegesana
#  Student UT EID: nv7342

import sys


# This class represents one soldier.
class Link(object):
    # Constructor
    def __init__(self, data):
        self.data = data
        self.next = None

    def __str__(self):
        return str(self.data)


class CircularList(object):
    # Constructor
    def __init__(self):
        self.first = None
        self.last = None

    # Is the list empty
    def is_empty(self):
        return self.first is None

    # Append an item at the end of the list
    def insert(self, data):
        newLink = Link(data)
        if self.is_empty():
            self.first = newLink
            self.last = self.first
            self.first.next = self.first
            self.last.next = self.first
        else:
            self.last.next = newLink
            self.last = self.last.next
            self.last.next = self.first

    # Find the node with the given data (value)
    # or return None if the data is not there
    def find(self, data):
        if self.is_empty():
            return None
        else:
            found = self.first
            while found.data != data:
                found = found.next
                if found.data != data and found == self.first:
                    return None
            return found


    # Delete a Link with a given data (value) and return the node
    # or return None if the data is not there
    def delete(self, data):
        node = self.find(data)
        if self.is_empty() or node is None:
            return None
        else:
            if (self.first == self.last):
                self.first = None
                self.last = None
                return node.data
            found = self.first
            prev = self.last
            while found.data != data:
                prev = prev.next
                found = found.next
                if found.data != data and found == self.first:
                    return None
            ret = found
            if (found == self.first):
                self.first = found.next
                self.last.next = self.first
            elif (found == self.last):
                self.last = prev
                self.last.next = self.first
            else:
                prev.next = found.next
        return ret.data


    # Delete the nth node starting from the start node
    # Return the data of the deleted node AND return the
    # next node after the deleted node in that order
    def delete_after(self, start, step):
        start = self.find(start)
        if start is None:
            return None, None
        dele = start
        for i in range(step-1):
            dele = dele.next
        if dele is None:
            return None, None
        ret = self.delete (dele.data), dele.next.data
        return ret

    # Return a string representation of a Circular List
    # The format of the string will be the same as the __str__
    # format for normal Python lists
    def __str__(self):
        printList = []
        curr = self.first
        while True and self.first is not None:
            printList.append(curr.data)
            curr = curr.next
            if curr == self.first:
                break
        return str(printList)


# Input: Number of soldiers
# Outupt: Circular list with one link for each soldier
#         Data for first soldier is 1, etc.
def create_circular_list(num_soldiers):
    soldiers = CircularList()
    for i in range(1,num_soldiers+1):
        soldiers.insert(i)
    return soldiers

# Input: circular list representing soldiers
#        data for the soldier to start with (1, 2...)
#        number of soldiers to count before identifying one to die
# Output: printed list of soldiers, in order they died
def process_Josephus(my_list, num_soldiers, start_data, step_count):
    printList = []
    soldiers = create_circular_list(num_soldiers)
    add = start_data
    while not soldiers.is_empty():
        deleted = soldiers.delete_after(add, step_count)
        add = deleted[1]
        printList.append(deleted[0])
        if (deleted[0]==deleted[1]):
            break
    for i in printList:
        print (i)
    return printList


''' ##### DRIVER CODE #####
    ##### Do not change, except for the debug flag '''


def main():

    # Debug flag - set to False before submitting
    debug = False
    if debug:
        in_data = open('josephus.in')
        # in_data = open('autograde/test_cases/input_4.txt')
    else:
        in_data = sys.stdin

    # read the three numbers from the file
    line = in_data.readline().strip()
    num_soldiers = int(line)

    line = in_data.readline().strip()
    start_data = int(line)

    line = in_data.readline().strip()
    step_count = int(line)

    # Create cirular list
    my_list = create_circular_list(num_soldiers)

    # Kill off soldiers
    process_Josephus(my_list, num_soldiers, start_data, step_count)


if __name__ == "__main__":
    main()
