class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False

class PrefixTree:
    def __init__(self):
        self.root = TrieNode()
       
        

    def insert(self, word: str) -> None:
        node=self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]

        node.is_word = True


    def search(self, word: str) -> bool:
        node=self.find_node(word)
        return node is not None and node.is_word 
        

    def startsWith(self, prefix: str) -> bool:
        return self.find_node(prefix) is not None

    def find_node (self, text:str):
        node = self.root
        for char in text:
            if char not in node.children:
                return None
            node=node.children [char]
        return node
        
        