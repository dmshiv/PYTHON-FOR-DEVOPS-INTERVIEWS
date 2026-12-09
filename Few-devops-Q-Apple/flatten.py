#Q

nested = [["app-1", "app-2"], ["app-3"], ["app-4", "app-5"]]

flattened = [item  for sublist in nested  for item in sublist  ]
print(flattened)
# Output: ['app-1', 'app-2', 'app-3', 'app-4', 'app-5']
#A double loop inside a list comprehension (for sublist... for item...) 
#flattens nested structures cleanly.

