#recurssions:means divide and conquer
#types of recurssions
'''1direct
2in-direct
3head
4tail=dierct (same1&4)
5linear
6tree
7nested** #(imp)
#these are the types of recursions'''


#write a code to print n numbers in descending order using
#direct-function in recurssion

'''def direct(n):
    if n==0:                     # tail and direct recurssion(same)
        return
    print(n)
    direct (n-1)
n=int(input("enter the numbers:"))
direct(n)'''

#write a code to check whether the given number is even or odd using indirect function
'''def is_even(n):
    if n==0:
        return True
    return is_odd(n-1)
def is_odd(n):
    if n==0:
        return False
    return is_even(n-1)
n=int(input("enter a number:"))
print("even:",is_even(n))'''

#write a code to print n values using head recurssion
def head(n):
        if n==0:
            return
        head(n-1)
        print(n)
n=int(input("enter the number:"))
head(n)

#write a code to print the sum of n natural numbers using linear recursion
'''def linear(n):
    if n==0:
        return 0
    return n+ linear(n-1)
n=int(input("enter he number:"))
print("sum:",linear(n))'''

#write a code to print a number in fibonacci series using
#its index by tree recursion
'''def tree(n):
    if n<=1:
        return n
    return tree(n-1)+tree(n-2)
n=int(input("enter the index:"))
print("fibo:",tree(n))'''

#write a code to convert a number to zero using nested recursion''
'''while True:
        def timer(n):
            if n<=0:
                return 0
            return timer(timer(n-1))
        n=int(input("enter the number:"))
        print(timer(n))'''

#tasks in recursion
'''def fact(n):
    if n==0 or n==1:
        return 1
    return n*fact(n-1)
n=int(input("enter the number:"))
print("factorial:",fact(n))'''

#write a code to print n fibonacci numbers
#ex:7,
#output:0 1 1 2 3 5 8
def fib(n):
    if n<=1:
        return n
    return fib(n-1)+fib(n-2)
n=int(input("enter the numbers:"))
for i in range(n):
    print(fib(i),end=" ")













































