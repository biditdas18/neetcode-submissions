class MyHashMap:

    def __init__(self):
        self.dictionary = {}

    def put(self, key: int, value: int) -> None:
        self.dictionary[key] = value  # just assign

    def get(self, key: int) -> int:
        return self.dictionary.get(key, -1)  # return -1 if not found

    def remove(self, key: int) -> None:
        if key in self.dictionary:
            del self.dictionary[key]

        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)