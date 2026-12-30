from exceptions import InvalidSeatError
from tabulate import tabulate
class SeatMap: 
    def __init__(self): 
        self.num_rows = 4 
        self.num_cols = 5 
        self.seats = [
            ["  ","C1","C2","C3","C4","C5"],# 0 
            ["R1",".",".",".",".","."],
            ["R2",".",".",".",".","."],
            ["R3",".",".",".",".","."],
            ["R4",".",".",".",".","."],
        ]

    def __getitem__(self, key: tuple):
        row = key[0]
        col = key[1]
        if row < 1 or row > self.num_rows or col < 1 or col > self.num_cols: 
            raise InvalidSeatError("Invalid seat number")
        else: 
            return self.seats[row][col]

    def __setitem__(self, key, value):
        row = key[0]
        col = key[1]
        if row < 1 or row > self.num_rows or col < 1 or col > self.num_cols: 
            raise InvalidSeatError("Invalid seat number")
        else: 
            self.seats[row][col] = value 

    def __contains__(self, item):
        for row in self.seats[1:]: 
            if item in row[1:]: 
                return True 
        return False 

    def __iter__(self):
        for row in self.seats[1:]: 
            for seat in row[1:]: 
                yield seat 

    def __len__(self):
        return self.num_rows * self.num_cols 

    def __str__(self): 
        s_map = tabulate(self.seats,headers="firstrow",tablefmt="grid")
        return s_map
