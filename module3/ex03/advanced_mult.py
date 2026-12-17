#!/usr/bin/env python3 

table = 0

while table <= 10:
    print ("pyTable of",{table},end=": ")
    num = 0
    while num <= 10:
        print (num * table,end=" ")
        num += 1
    print()
    table += 1
