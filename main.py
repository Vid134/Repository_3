#Question10------>  Even and odd numbers
#the python list given
numbers = [10,501,22,37,100,999,87,351]

for even_num in numbers: #to find the even number in list above
    if even_num % 2 == 0: #number modulus 2 in which the remainder must be zero,then its even number
        print("Even_numbers:",even_num) #to print even number from the list

for odd_num in numbers:  #to find the odd number in list above
    if odd_num % 2!= 0:  #number modulus 2 in which the remainder must not be zero,then its odd number
        print("Odd_numbers:",odd_num) ##to print odd number from the list

#Question2-------> Prime numbers
numbers = [10,501,22,37,100,999,87,351]

def is_prime(num): #def is a function
    if num < 2: #prime number cannot be 0 and 1, so num less than 2 cannot be prime number
        return False
    for i in range(2,int(num ** 0.5)+1):
        if num % i==0:  # The modulo operator is used to check divisibility. If n % i == 0, then i is a divisor of n, indicating that the number is not prime.
            return False #return fals eif its not a prime number
        
    return True #If no divisor is found then its a prime number

prime_numbers = [n for n in numbers if is_prime(n)]   
print("Prime numbers:",prime_numbers)  #to print the prime numbers
print("Count of prime numbers:", len(prime_numbers))  #to print the count of prime numbers from the list


#Question3------> to find the happy numbers
numbers = [10,501,22,37,100,999,87,351] #list of numbers

def is_happy(num): #def is a function used in python,takes an integer num as an input
    seen = set() #a set called seen is initialised to keep track of the numbers encountered during process
    while num != 1 and num not in seen: #the loop continues until n is not equal to 1(not happy number) and n has not been encountered before (detect cycles)
        seen.add(num) #the current value of n is added to the seen set
        num = sum(int(d)**2 for d in str(num)) #square the digit and add to sum
    return num == 1 #Return true if 1 is reached,false otherwise

happy_numbers = [n for n in numbers if is_happy(n)]
print("Happy numbers:", happy_numbers)  #to print happy numbers in the list
print("Count of happy numbers:", len(happy_numbers))   #to count the happy numbers in the list

#Question4 --------> to find the sum of first and last number of an integer
#let us first consider one number
number = 2345

number = str(number) #lets 

first_digit = int(number[0])
last_digit = int(number[-1])

addition = first_digit + last_digit

print("The sum of first and last digit:",addition)

#Question5 --------> to find the ways to make Rs.10 using Rs.1,Rs.2,Rs.5,Rs.!0

print("Ways to make Rs.10:") #to print the ways to make Rs.10
for a in range(11): #lets take range of 11,so until 10 we can take,for Rs1
    for b in range(6): #lets take a range of 6,so until 5 we can take ,for Rs2
        for c in range(3): #lets take a range of 3,so until 2 we canntake , for rs 5
            for d in range(2): #lets take an range of 2, so we can take upto 1, for rs.10
                if a*1 + b*2 + c*5 + d*10 == 10: #trying the range of above in which it should be equal to 10
                    print(f"1Rs: {a}, 2Rs: {b}, 5Rs: {c},10Rs: {d}") #to print the each coins in order to make 10Rs


#Question6 --------> To find the duplicates in three lists
#let us make three lists of our own by giving the value we wish

list1 = [12,13,14,15]
list2 = [14,15,16,17]
list3 = [16,17,15,14]

duplicates = set(list1) & set(list2) & set(list3) # to find the duplicates in all the three lists
print("Duplicates in all the lists:",list(duplicates)) #to print the duplicates in the lists


#Question7 ---------> To find the first non repeating element in a list

nums= [2,4,5,7,2,4,7] #let us consider the nums list,for example

count_dict = {} #dictionary to count occurences
for num in nums:
    count_dict[num] = count_dict.get(num,0) + 1
 #finding the first element with count 1
first_non_repeating = None #first non repeating should be given none
for num in nums:
    if count_dict[num] == 1: #if dict_num count is equal to 1,then the first non repeating will be one
        first_non_repeating = num
        break #it will break if the condition is satisfied

print("List of numbers:",nums) #to print the list of numbers
if first_non_repeating is not None:
    print("First non-repeating element:",first_non_repeating)#it will print non repeating num
else:
    print("No non-repeating element found")#if the above condition doesnot happen,it shouws no non repeating element found 


#Question8 -------->To find the minimum element in a rotated sorted list
rotating_list = [2,4,5,6,7,8,0,1] #let us consider the rotating list 
min_element = min(rotating_list)#min element is the one which gives the smallest num from a list
sorted_rotating_list = sorted(rotating_list)
print("\n Rotated sorted list:",rotating_list)#to print the rotating list
print("Sorted rotating list:",sorted_rotating_list)#to print sorted list of numbers
print("Minimun element in the list:",min_element)#to print the minimum element
 

#Question9 -------->To find the triplet whose sum equals to 59
numbers1 =[10,20,30,9] #lets assign the following list to numbeers1
sum = 59  #sum value is equal to 59
triplet = []
#Checking every combination of 3 different elements
for i in range(len(numbers1)):
    for j in range(i + 1,len(numbers)):
        for k in range(j +1,len(numbers1)):
            if numbers1[i] + numbers1[j] + numbers1[k] ==sum:
                triplet.append((numbers1[i],numbers1[j],numbers1[k]))

print("List:",numbers1) #to print the list
print("Sum:",sum)#to print the sum or value
if triplet:
    print("Triplets with sum:",sum, "are:", triplet) # to print the trplet
else:
    print("No triplet found with sum:",sum)#to print no triplet found, if the above condition is false




#Question10 -------> To check if the sublists with sum equal to zero exists

numbers2 = [4,2,-3,1,6] #lets assign the numbers2 with the given list
sum_zero = False #Lets assign sum _zero with false initially

prefix_sum = 0 #we use prefix sums to detect zero sum sub array
seen_sums = set() #seen sums should be empty set
#to keep the track of running sum
for num in numbers2:
    prefix_sum += num
    if prefix_sum == 0 or prefix_sum in seen_sums:
        sum_zero = True
        break #to break the loop once its condition is done
    seen_sums.add(prefix_sum)
    
print("\nList:",numbers2) #to print the numbers2
if sum_zero:
    print("There exists a sublist with sum = 0") #if the sublist with zero sum exists, it prints 
else:
    print("No sublist found with sum =0")#if the abopve condition doesnot apply, it shows no sublist found with sum equal to zero
    