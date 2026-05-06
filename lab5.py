#Question One: "Perfect Numbers"
def is_perfect(n):
    divisors = []
    sum = 0
    if n < 0:
        print("Please enter a positive number")
        return   # to stop the function from running further

    for i in range(1, n):
        if n % i == 0:
            divisors.append(i)
            sum += i
    #print("Divisors:", divisors) 
    #print("Sum of divisors:", sum)
    if sum == n:
        return True
    else:
        return False
is_perfect(28)

#Question Two: "Perfect numbers up to k" 
def perfect_numbers_up_to(k):
    perfect_numbers = []
    for i in range(1, k + 1):
         if is_perfect(i):
               perfect_numbers.append(i)
    print(f"Perfect numbers up to {k}: {perfect_numbers}")
    print(len(perfect_numbers))
perfect_numbers_up_to(34969)

# Question Three: "Down-Up"
def down_up(n):
    numbers = []
    for i in range(n, 1, -1):
        numbers.append(i)
    for j in range(1, n + 1):
        numbers.append(j)
    print(numbers)   
down_up(5)

#Question Four: "The Back Room, The Back Room"   
def make_even(nums):
    for i in nums:
        if i % 2 != 0:
            nums[nums.index(i)] = i - 1
    print(nums)

#Question Five: "Longest Increasing Subsequence" : This took me alot of time
def longest_increasing(x):
    if not x:
            return None
    longest = [] #the best (longest) sequence found so far
    current = [] #the current sequence being built
    for i in range(1, len(x)): 
        if x[i] > x[i - 1]:
            current.append(x[i])
        else:
            if len(current) > len(longest):
                longest = current
            current = [x[i]]

    if len(current) > len(longest):
        longest = current
    print(longest)
   

# QUESTION SIX: "Frequencies"
def character_count(s):
    counts = {}  # To store characters and their counts
    counted_characters = set()  # To keep track of characters I've already counted
    for char in s:
        if char == " ": #spaces are not counted
            continue
        if char not in counted_characters:
            count = s.count(char)
            counts[char] = count
            counted_characters.add(char)
    return counts   
character_count("hello world")

#Question Seven: "Maps" This function doubles each character in the string
def map_char(f, msg):
    list = []
    for char in msg:
        list.append(f(char))
    print(list)
map_char("Hello" , "Hello world")

#QUestion Eight: Ignition    
def ignition(monitor_msg, bunsen_msg):
    frequency_list = []
    counted = set()
    for char in monitor_msg:
        if char not in counted:
            frequency_list.append(bunsen_msg.count(char))
            counted.add(char)
    frequency_list.sort()
    return frequency_list

ignition("Hello", "Hello World")




            


