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

    def __str__(self): 
        return f"{self.map}"

    def remove(self,key): 
        if isinstance(key,self.key_dtype): 
            if key in self.map: 
                # delete the key value pair 
                self.map.pop(key)
            else: 
                raise KeyError(f"{key} is not there in map")
        else: 
            raise ValueError(f"Invalid Key type. Key should be {self.key_dtype}")
        
student = Map(str,str)
# student.add("Age","13")
# print(student)
# student.remove("Name")
print(student["Age"])