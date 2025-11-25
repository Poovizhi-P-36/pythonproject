def fibonacci(n):
  first=0
  second=1
  third=0
  while n>0:
    third=first+second
    first=second
    second=third
    n=n-1
   # print(third,end=" ")
  print(third)
n=int(input("enter number:"))
fibonacci(n)
