# n=1234
# res=0
# while n>0:
#     ld=n%10
#     res=res*10+ld
#     n=n//10
# print
# ---------------------------------------------------------------
# # 2.Find the First Non-Repeating Character. input="swiss"
# s=input('enter the string')
# out={}
# for i in s:
#     if i in out:
#         out[i]+=1
#     else:
#         out[i]=1
# print(out)
# for i in out:
#     if out[i]==1:
#         print(i)
#         break
# -----------------------------------------------------
# OR
# def sam(s,out={}):
#     for i in s:
#         if i in out:
#             out[i]+=1
#         else:
#             out[i]=1
#     print(out)
#     for j,k in out.items():
#         if k==1:
#             print(j)
#             break
# sam('swiss')
# _________________________________________________
# 3.Find the Missing Number in an Array.input=[1, 2, 3, 5]
# def sam(l,c=0,out=[]):
#     for i in range(0,len(l)+3):
#         out+=[l[0]+c]
#         c+=1
#     return out
# print(sam([1, 2, 3, 5]))
# ----------------------------------------------------
# # 4.Find Duplicate Number (Array of n+1 Integers). input=[3, 1, 3, 4, 2,2]
# l=eval(input('enter the list'))
# out= {}
# for i in l:
#     if i not in out:
#         out[i]=1
#     else:
#         out[i]+=1
# print(out)
# for j,k in out.items():
#     if k>1:
#         print(j)
#         break
# ________________________________________________________
def sam(s1,s2):
    if len(s1)!=len(s2):
        return False
    d={}
    for i in s1:
        d[i]=d.get(i,0)+1
    print(d)
    for i in s2:
        if i not in d or d[i]==0:
            return False
        d[i]-=1
    return True
print(sam('listen','silent'))
print(sam('apple','pale'))
print(sam('hello','world'))
