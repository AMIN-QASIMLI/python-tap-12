"""Task 5"""

def switch_calendar(day, month, year):
    if ((year%4==0 and year%100>0) or year%400==0) and (month==2 and day==28):day+=1
    elif month==2 and (day==28 or day==29):
        day=1
        month+=1
    elif (month==1 or month==3 or month==6 or month==8 or month==10 or month==12) and day==30:day+=1
    elif day>=30:
        day=1
        if month+1==13:
            month=1
            year+=1
        else:month+=1
    else:
        day+=1
    return f"{day}/{month}/{year}"

def minus_calendar(d1, d2):
    date1=str(d1).split("/")
    count=0
    if d1==d2:
        return 0
    while d2!=switch_calendar(int(date1[0]), int(date1[1]), int(date1[2])):
        count+=1
        date1=switch_calendar(int(date1[0]), int(date1[1]), int(date1[2])).split("/")
    return count

"""Task 6"""

def find_average(l):
    sum=0
    for n in l:sum+=n
    return sum/len(l)

"""Task 7"""

def count_zero(l):
    count=0
    for n in l:
        if n==0:count+=1
    return count

def count_positives(l):
    count=0
    for n in l:
        if n>0:count+=1
    return count

def count_negatives(l):
    count=0
    for n in l:
        if n<0:count+=1
    return count

"""Task 8"""

def find_min(l):
    min=l[0]
    for n in l:
        if n<min:min=n
    return min

def find_max(l):
    max=l[0]
    for n in l:
        if n>max:max=n
    return max

"""Task 9"""

def reverse_list(l):
    n_l=l[::-1]
    return n_l

"""Task 10"""

def is_prime(n):
    if n==2:
        return True
    for i in range(2,n):
        if n%i==0:
            return False
    return True

def count_primes(l):
    count=0
    for n in l:
        if is_prime(n):count+=1
    return count

"""Task 11"""

# A=[2,466,"sdas",3.24,"faa.."]
# B=[45,"wqee",5.65,"cvte",23]
# C=[34,46,"2as",4.3,".",5,"ss",6.5,"ckjke",823]

# def mix(a,b,c):
#     acc_a=0
#     acc_b=0
#     for i in range(len(c)):
#         if i%2==0:
#             c[i]=a[acc_a]
#             acc_a+=1
#         else:
#             c[i]=b[acc_b]
#             acc_b+=1
#     return c

# print(mix(A,B,C))

"""Task 12"""

# from random import randint

# l=[randint(-4,4) for _ in range(4)]

# def copy_sort(l):
#     n_l=[]
#     for i in l:
#         if i<0:n_l.append(i)
#     for i in l:
#         if i==0:n_l.append(i)
#     for i in l:
#         if i>0:n_l.append(i)
#     return n_l

# n_l=copy_sort(l)

# print(n_l)

"""Task 13"""

# from random import randint

# l=[randint(-4,4) for _ in range(5)]

# def sort_list(l):
#     len_l=len(l)
#     for i in range(len_l):
#         for j in range(0, len_l-i-1):
#             if l[j]>l[j+1]:l[j],l[j+1]=l[j+1],l[j]
#     return l

# print(sort_list(l))

"""Task 14"""

# M=[1,2,3,4,2,8,7]
# N=[4,2,5,7,8]

# def intersection(l1,l2):
#     n_l=[]
#     for i in l1:
#         if i not in n_l and i in l2:n_l.append(i)
#     for i in l2 :
#         if i not in n_l and i in l1:n_l.append(i)
#     return n_l

# print(intersection(M,N))

"""Task 15"""

# M=[1,2,3,4,2,8,7]
# N=[4,2,5,7,8]

# def distinction(l1,l2):
#     n_l=[]
#     for i in l1:
#         if i not in n_l and i not in l2:n_l.append(i)
#     return n_l

# print(distinction(M,N))