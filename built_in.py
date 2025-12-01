# Write a Python program using map(), filter(), and reduce() to find the sum of
# squares of even numbers.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
map_numb = list(map(lambda x:x%2==0,numbers))
print(map_numb)
filter_numb = list(filter(lambda x:x%2==0,numbers))
print(filter_numb)
reduce_numb = 0
for i in numbers:
    if i%2==0:
      sq =  i*i
      reduce_numb += sq
print(reduce_numb)
