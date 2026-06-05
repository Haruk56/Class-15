sentence = input("Write a sentence")
flag = True
for i in sentence:
    if "a" == i :
        print("a is here")
        flag = False
        break
if flag == True:
        print("a not found")