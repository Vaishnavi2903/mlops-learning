sum_of_numbers = int(input("Enter a number for sum: "))   #sum of  1 to n, where n is 5

total_sum = 0 
i = 1

while i <= sum_of_numbers:
    total_sum = total_sum + i
    i+=1

print(total_sum)
