#  File: BST_Cipher.py
#  Student Name:
#  Student UT EID:
#  Partner Name: [DELETE if you did not work with a partner.]
#  Partner UT EID: [DELETE if you did not work with a partner.]

import sys

# One node in the BST Cipher Tree


class Node:
    def __init__(self, ch):
        self.ch = ch
        self.left = None
        self.right = None


# The BST Cipher Tree
class Tree:

    # Create the BST Cipher tree based on the key
    def __init__(self, key):
        # This is for debug purposes only.
        # Comment out or delete before submitting.
        # key_tree.BST_print()
        self.root = None
        cleanText = self.clean(key)
        for i in cleanText:
            self.insert(i)

    # Insert one new charater/Node to the BST Cipher tree
    # If the character already exists, don't add it.
    def insert(self, ch):
        if self.root is None: #if tree is empty
            self.root = Node(ch)
            return
        current = self.root
        while True: #keeps looping
            if ch < current.ch: #moves left if character is smaller
                if current.left is None:
                    current.left = Node(ch)
                    return
                current = current.left
            elif ch > current.ch: #moves right if character is larger
                if current.right is None:
                    current.right = Node(ch)
                    return
                current = current.right
            else: #if character already exists, then doesnt add it
                return


    # Encrypts a text message using the BST Tree
    def encrypt(self, message):
        message = self.clean(message)
        encrypted = ""
        for i in message:
            encrypted += self.encrypt_ch(i) #encrypts each character
            encrypted += "!" #used as delimiter
        encrypted = encrypted.rstrip("!") #removes last !
        return encrypted

    # Encrypts a single character
    def encrypt_ch(self, ch):
        path = ""
        current = self.root
        while current is not None:
            if ch == current.ch:
                if path == "": #if ch is the root
                    path = "*"
                return path
            if ch < current.ch:
                current = current.left #moves to left child
                path += "<"
            else:
                current = current.right #moves to right child
                path += ">"
        return path

    # Decrypts an encrypted message using the BST Tree
    def decrypt(self, codes_string):
        decrypted = ""
        codes = codes_string.split("!") #splits into blocks of code
        for str in codes:
            d = self.decrypt_code(str) # decrypts each block
            if d is not None:
                decrypted += d  # adds if the decryption is valid
        return decrypted

    # Decrypts a single code
    def decrypt_code(self, code):
        char = ""
        curr = self.root
        for i in code:
            if i == "*": #if it is the root
                char = curr.ch
                return char
            elif i == "<": #if need to move left
                if curr.left is None:
                    return
                curr = curr.left
            elif i == ">": #if need to move right
                if curr.right is None:
                    return
                curr = curr.right
        char = curr.ch
        return char


    # Get printed version of BST for debugging
    def BST_print(self):
        if self.root is None:
            return "Empty tree"
        self.BST_print_helper(self.root)

    # Prints a BST subtree
    def BST_print_helper(self, node, level=0):
        if node is not None:
            if node.right is not None:
                self.BST_print_helper(node.right, level + 1)
            print('     ' * level + '->', node.ch)
            if node.left is not None:
                self.BST_print_helper(node.left, level + 1)

    def clean(self, text):
        cleanText = ""
        for i in range(len(text)):
            if (self.isValidCh(text[i])):
                cleanText += text[i]
        return cleanText

    # Utility method
    def isValidLetter(self, ch):
        if (ch >= "a" and ch <= "z"):
            return True
        return False

    # Utility method
    def isValidCh(self, ch):
        if (ch == " " or self.isValidLetter(ch)):
            return True
        return False


''' ##### DRIVER CODE #####
    ##### Do not change, except for the debug flag '''


def main():

    # Debug flag - set to False before submitting
    debug = False
    if debug:
        in_data = open('bst_cipher.in')
    else:
        in_data = sys.stdin

    # read encryption key
    key = in_data.readline().strip()

    # create a Tree object
    key_tree = Tree(key)

    # read string to be encrypted
    text_message = in_data.readline().strip()

    # print the encryption
    print(key_tree.encrypt(text_message))

    # read the string to be decrypted
    coded_message = in_data.readline().strip()

    # print the decryption
    print(key_tree.decrypt(coded_message))


if __name__ == "__main__":
    main()
