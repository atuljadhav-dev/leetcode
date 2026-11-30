class ListNode:
    def __init__(self, key: int, val: int):
        self.key = key
        self.val = val
        self.next = None

class MyHashMap:
    def __init__(self):
        # create the bucket and use hash func to store the val
        self.size = 769
        self.buckets = [ListNode(0, 0) for _ in range(self.size)]

    def _hash(self, key: int) -> int:
        # select which bucket
        return key % self.size

    def put(self, key: int, value: int) -> None:
        h = self._hash(key)
        curr = self.buckets[h]#find bucket
        while curr.next:
            if curr.next.key == key:
                # check if key already present if yes update else find last node
                curr.next.val = value
                return
            curr = curr.next
        curr.next = ListNode(key, value) #add last node

    def get(self, key: int) -> int:
        h = self._hash(key)
        curr = self.buckets[h].next
        while curr:
            if curr.key == key:
                # find key node 
                return curr.val
            curr = curr.next
        return -1

    def remove(self, key: int) -> None:
        h = self._hash(key)
        curr = self.buckets[h]
        while curr.next:
            if curr.next.key == key:
                # attach key nodes prev node to key nodes next node
                curr.next = curr.next.next
                return
            curr = curr.next

# class MyHashMap:

#     def __init__(self):
#         self.keys=[]
#         self.vals=[]

#     def put(self, key: int, value: int) -> None:
#         if key in self.keys:
#             self.vals[self.keys.index(key)]=value
#         else:
#             self.keys.append(key)
#             self.vals.append(value)

#     def get(self, key: int) -> int:
#         if key in self.keys:
#             return self.vals[self.keys.index(key)]
#         else:
#             return -1
#     def remove(self, key: int) -> None:
#         if key in self.keys:
#             i=self.keys.index(key)
#             self.keys.remove(key)
#             self.vals.pop(i)
# time complexity (n)
# space (n)

# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)