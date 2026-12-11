class Map: 
    def __init__(self,key_dtype,value_dtype): 
        self.key_dtype = key_dtype
        self.value_dtype = value_dtype
        self.map = {}

    
student = Map(str,str)