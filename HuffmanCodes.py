#  File: HuffmanCodes.py
#  Student Name:
#  Student UT EID:

from PriorityQueue import PriorityQueue
#from jmespath.ast import current_node


class Huffman_Node(object):

    def __init__(self, ch=None, count=0, left=None, right=None):
        self.ch = ch
        self.count = count
        self.left = left
        self.right = right
        self.code = ''
    def __lt__(self, other):
        return self.count < other.count
    def __str__(self):
        result = []
        if self.ch:
            result.append(f'{self.ch} {self.count} - Code: {self.code}')
        if self.left:
            result.append(self.left.__str__())
        if self.right:
            result.append(self.right.__str__())
        return '\n'.join(result)

class Huffman_Tree():

    def __init__(self, input=''):
        self.freq_table = {}
        self.build_freq_table(input)
        self.root = self.build_tree(input)
        self.generate_codes(self.root, '')


    def __str__(self):
        if self.root is None:
            return ''
        else:
            return str(self.root)

    def build_freq_table(self, inputString):
        for i in range(len(inputString)):
            key = inputString[i]
            if key in self.freq_table.keys():
                self.freq_table[key] = self.freq_table[key] + 1
            else:
                self.freq_table[key] = 1

    def build_tree(self, inputString):

        # Build a priority queue of frequency, character pairs
        priorities = PriorityQueue()
        for key in self.freq_table:
            node = Huffman_Node(ch=key, count=self.freq_table[key])
            priorities.push(node)


        # Builds a huffman tree
        while (priorities.get_size() > 1):
            # Dequeue 2 lowest-priority nodes
            left = priorities.pop()
            right = priorities.pop()

            # Make a parent for the two nodes
            freqSum = right.count + left.count
            parent = Huffman_Node(count=freqSum, left=left, right=right)

            # Enqueue parent back into priority queue
            priorities.push(parent)

        return priorities.pop()
    def generate_codes(self, node, code):
        if node is None:
            return
        node.code = code
        self.generate_codes(node.left, code + '0')
        self.generate_codes(node.right, code + '1')
    def encrypt(self, code):
        code = code.lower() # Convert message to lowercase
        code_dict = self.codeDict() # Generate the Huffman code dictionary
        encrypted_message = ''
        for ch in code:
            if ch in code_dict:
                encrypted_message += code_dict[ch] #adds the encoded value
        return encrypted_message
    def decrypt(self, encrypted_message):
        decoded_message = ''
        current_node = self.root #starts from the root of the tree
        for ch in encrypted_message:
            if ch == '0':
                current_node = current_node.left #moves left on 0
            else:
                current_node = current_node.right #moves right on 1
            if current_node.ch is not None: #if a leaf node is reached
                decoded_message += current_node.ch #adds the leaf to decoded message
                current_node = self.root #restarts the process
        return decoded_message
    def codeDict (self, currentNode = None, dictionary = {}):
        if currentNode is None:
            currentNode = self.root
        if currentNode.ch is not None: # If it's a leaf node, store the code
            dictionary [currentNode.ch] = currentNode.code
        if currentNode.left is not None: #traversing left subtree
            self.codeDict(currentNode.left, dictionary)
        if currentNode.right is not None: #traversing right subtree
            self.codeDict(currentNode.right, dictionary)

        return dictionary

''' DRIVER CODE '''

def main():
    MESSAGE_KEY = "when zombies arrive, quickly fax judge pat.9876543210"
    huff_tree = Huffman_Tree(MESSAGE_KEY)
    print(huff_tree)

    in_data = open('message.in')
    line = in_data.readline().strip()

    try:
        while line != '':
            encrypted_message = huff_tree.encrypt(line)
            decrypted_message = huff_tree.decrypt(encrypted_message)
            # Print the original and encrypted messages
            print("Original:", line)
            print("Encrypted:", encrypted_message)
            print("Decrypted:", decrypted_message)
            print ("")
            line = in_data.readline().strip()
    except EOFError:
        pass

if __name__ == "__main__":
    main()
