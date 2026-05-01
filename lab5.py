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
      #Is it the same as print("True")?
    else:
        return False
      # Is this the same as print("False")?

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
def longest_increasing(array):
    longest = [] #the best (longest) sequence found so far
    current = [] #the current sequence being built
    for i in range(len(array)):
        if i == 0 or array[i] > array[i - 1]:
            current.append(array[i])
        else:
            if len(current) > len(longest):
                longest = current
            current = [array[i]]
         
    if len(current) > len(longest):
        longest = current
    print(longest)
   

# QUESTION SIX: "Frequencies"
def character_count(s):
    list_of_characters = {}  # To store characters and their counts
    counted_characters = set()  # To keep track of characters I've already counted
    for character in s:
        if character not in counted_characters:
            count = s.count(character)
            print(f"{character}: {count}")
            counted_characters.add(character)
            list_of_characters.append({character: count})
         
character_count("hello world")

#Question Seven: "Maps"
def map_char(f, msg):
    
    

# def ignition(monitor_msg, bunsen_msg):
#     """ Replace this with your code for Question Eight ("Ignition"). """