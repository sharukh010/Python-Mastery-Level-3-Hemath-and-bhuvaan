class SizeError(Exception): 
    pass 

class IndexTypeError(Exception): 
    pass 

class NegativeIndexError(Exception): 
    pass 

class IndexOutOfBoundError(Exception): 
    pass 


class Array: 
    def __init__(self,_type,size): 
        if size<= 0: 
            raise SizeError("Size should be greater than 0")
        self._type = _type # data type  
        self.size = size # size 
        self.items = [None for i in range(self.size)]

    def __setitem__(self, key, value):
        if not isinstance(key,int): 
            raise IndexTypeError("Indexing should be an int")
        if key < 0: 
            raise NegativeIndexError("Indexing cannot be negative")
        if key >= self.size: 
            raise IndexOutOfBoundError("Index out of range")
        if not isinstance(value,self._type): 
            raise ValueError(f"Invaild value for type {self._type}")
        self.items[key] = value 

    def __getitem__(self, key):
        if not isinstance(key,int): 
            raise IndexTypeError("Index should be an int")
        if key < 0: 
            raise NegativeIndexError("Indexing cannot be negative")
        if key >= self.size: 
            raise IndexOutOfBoundError("Index out of range")
        return self.items[key]

    def __iter__(self):
        for item in self.items: 
            yield item 


    def __contains__(self, item):
        return item in self.items
    
    def __len__(self):
        return self.size 
    
    def __str__(self): 
        return f"Array({str(self.items)})"

    
nums = Array(int,5)
nums[0] = 1 
nums[1] = 2 
nums[2] = 3 
nums[3] = 4 
nums[4] = 5 
# for num in nums: 
#     print(num)
print(min(nums))
print(max(nums))
print(sum(nums))