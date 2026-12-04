#Q.

from collections import Counter

errors = ["Timeout", "NullPointer", "Timeout", "DatabaseDown", "Timeout", "NullPointer"]

most_common_error = Counter(errors).most_common(2)

#(1) ? It returns a list containing the most frequent item and its count.
#[("Timeout", 3)]

#if u put (2) u will get as - [('Timeout', 3), ('NullPointer', 2)]

#u need only [("Timeout", 3)] the top with most so we write [0] 
#so it picks up [('Timeout', 3), ('NullPointer', 2)]
                    #0                       #1
#[("Timeout", 3)]

print(most_common_error)
# Output: ('Timeout', 3)