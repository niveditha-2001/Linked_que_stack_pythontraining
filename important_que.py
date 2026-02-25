# 1.Write a program for Left rotation of the list
# Ex: Input:l=[1,2,3,4,5,6,7]
# N=3(3 times left rotations)
# output:[4,5,6,7,1,2,3]

# def left_rotate(lst, N):
#     N = N % len(lst)  # To handle cases where N > len(lst)
#     return lst[N:] + lst[:N]
# l = [1, 2, 3, 4, 5, 6, 7]
# N = 3
# rotated_list = left_rotate(l, N)
# print("Output:", rotated_list)


'''2.Input string: PYTHO.COTS
Output Char:T
which character occured more times for the first.'''
# s="PYTHO.COTS"
# d={}
# for i in s:
#     if i not in d:
#         d[i]=1
#     else:
#         d[i]+=1
# print(d)
# for i in d:
#     if d[i]>1:
#         print(i)
#         break

'''
1 2 3 4
0 2 3 4
0 1 3 4
0 1 2 4
0 1 2 3
'''
# for i in range(0,5):
#     for j in range(0,5):
#         if i==j:
#             continue
#         else:
#             print(j,end=" ")
#     print()

'''finding the elements in an array which are greater than its 
right most values like a[]={27,5,17,4,25,9,2,3}
output: b[]={27,17,25,9} '''
# a=[27,5,17,4,25,9,2,3]
# b=[]
# for index in range(len(a)-1):
#     if(a[index] > a[index + 1]):
#         b.append(a[index])
# print(b)

# List = 12,16,5,2,3
# 	Print the leader in the list
# 	Leader is the highest from the right side of the list
# 	Output :- 16,5,3
# l = [12, 16, 5, 2, 3]
# b=[]
# for i in range(len(l)-1):
#     if l[i]>l[i+1]:
#         b.append(l[i])
# else:
#     b.append(l[i+1])
# print(b)


# Swapping of two numbers in Python
# def sam(a,b):
#     a=a+b
#     b=a-b
#     a=a-b
#     print(a,b)
# sam(10,20)

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def has_loop(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True  # Loop detected
    return False  # No loop

# Example usage:
# Create nodes
head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(4)
head.next.next.next.next = head.next  # Create loop (4 → 2)

# Detect loop
print("Loop found:" if has_loop(head) else "No loop")