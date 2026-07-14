def rotations(s1,s2):
    if len(s1) != len(s2):
        return False
    return s2 in (s1+s1)
s1 = input("Etner string 1: ")
s2 = input("Enter string 2: ")
print(rotations(s1,s2))