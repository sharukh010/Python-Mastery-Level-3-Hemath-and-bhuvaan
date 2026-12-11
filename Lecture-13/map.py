class Map: 
    def __init__(self,key_dtype,value_dtype): 
        self.key_dtype = key_dtype
        self.value_dtype = value_dtype
        self.map = {}

    def add(self,key,value): 
        if isinstance(key,self.key_dtype) and isinstance(value,self.value_dtype):
            self.map[key] = value 
        else: 
            raise ValueError(f"Key data type should be {self.key_dtype} and Value data type should be {self.value_dtype}") 


student = Map(str,str)
student.add("Age",13)