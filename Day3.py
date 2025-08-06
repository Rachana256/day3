#factorial
#  1..n = int(input("enter a number:"))
# fact = 1
#for i in range(n,1,-1):
 #   fact = fact * i
  #  print(fact)

# 2..print sum of 1st 10 multiples of given no
#n=5
#10 15 20....50
#275
#num= int(input("enter a number:"))
#sum_multiples = sum(num* i for i in range(1,11))
#print("sum of first 10 multiples of", num, "is :",sum_multiples)

#(same above)n=int(input())
#print(n*55)

#searching in two types 
#1. linear search
#2. binary search (only some conditions)

#linear search
#list_1 = [1,7,9,4,6,2]]
#target = 7
#for i in range(len(list_1)):
 #   if target == list_1[i]:
  #      print(i)
   #     break

#binary search 
#list_1 = [1,2,3,4,5,6,7,8,9,10]
#target = 7
#start = 0
#end = 9
#index = -1
#while (start <=end):
  #  middle = (start + end) //2
   # if list_1[middle] == target:
    #    index = (middle)
    #     break
    #elif list_1[middle]>target:
     #   end = middle -1
    #elif list_1[middle]<target:
     #   start = middle +1
      #  print(index)
        
# triangle patter(right angle)
#n=int(input())
#for i in range(1,n+1):
 #   print("*" *i)

# inverted right angle triangle
#n=int(input())
#for i in range(n,0,-1):
 #   print("*" *i)

#number patter right angle
#n=int(input())
#for i in range (1,n+1):
 #   str1=""
  #  for j in range(1,i+1):
   #     str1=str1+str(j)+" "
    #print(str1)

#pyramid
n=int(input())
for i in range (1,n+1):
    print(" "*(n-1)+"* "*i)