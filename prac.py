# s=input('enter the string')
# i=0
# while i<len(s):
#     if '0'<=s[i]<='9':
#         print(s[i])
#     i+=1

# s=input('enter the string')
# v=''
# i=0
# while i<len(s):
#     if s[i] in 'aeiouAEIOU':
#         v=v+s[i]
#     i+=1
# print(v)

# l=eval(input('enter the list'))
# out=[]
# i=0
# while i<len(l):
#     if type(l[i]) in [int,float,complex,bool]:
#         out+=[l[i]]
#     i+=1
# print(out)

# s=input('enter the string')
# s1=0
# for i in s:
#     if 'a'<=i<='z':
#         s1+=ord(i)
# print(s1)

# t=eval(input('enter the tuple'))
# out=()
# for i in t:
#     if type(i)==str and len(i)%2==1:
#         out+=(i,)
# print(out)

# l=eval(input('enter the list'))
# s=0
# for i in l:
#     if type(i)==int:
#         s+=i
# print(s)

# n=int(input('enter the num'))
# res=1
# for i in range(1,n+1):
#     res=res*int(i)
# print(res)

# n=int(input('enter the num'))
# res=1
# i=1
# while i<=n:
#     res*=i
#     i+=1
# print(res)

# s=input('enter the string')
# out=0
# for i in s:
#     if '0'<=i<='9':
#         out+=int(i)
# print(out)

# n=int(input('enter the num'))
# temp=n
# res=0
# digit=len(str(n))
# while n>0:
#     ld=n%10
#     res=res+(ld**digit)
#     n=n//10
# if temp==res:
#     print('armstrong')
# else:
#     print('not armstrong')

# n=int(input('enter the num'))
# res=0
# digit=len(str(n))
# for i in str(n):
#     res+=int(i)**digit
# if res==n:
#     print("armstrong")
# else:
#     print("not armstrong")

# n=int(input('enter the num'))
# res=0
# while n>0:
#     ld=n%10
#     res+=ld
#     n=n//10
# print(res)

m=[3j,250,'hai',8.6,40,'moon']
n=[100,500,'bye',True,[1,2],7.5]
# out=[750,'haibye']
if len(m)==len(n):
    c=[]
    i=0
    while i<len(m):
        if type(m[i])==int and type(n[i])==int:
            c.append(m[i]+n[i])
        elif type(m[i])==str and type(n[i])==str:
            c.append(m[i]+n[i])
        i+=1
    print(c)
else:
    print("lengths are not same")






