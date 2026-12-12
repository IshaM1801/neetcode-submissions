class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False

class WordDictionary:

    def __init__(self):
        self.root=TrieNode()

        

    def addWord(self, word: str) -> None:
        node=self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node=node.children[char]
        node.is_word=True
        

    def search(self, word: str) -> bool:
        hello=self.root
        node=self.find_word(hello,word)
        return node is not None and node.is_word 
    
    def find_word(self,node:Optional[TrieNode],word:str)->bool:
        
        for index,char in enumerate(word):
            if char not in node.children and char!=".":
                return None
            elif char==".":  
                    if not node.children:
                        return None
                    for l,n in node.children.items():
                        result = self.find_word(n, word[index + 1:])
                        if result is not None and result.is_word ==True:
                            return result
                        
                    return None

         
            elif char!=".":
                node=node.children[char]
        return node
