#Q

expected = ["web-1", "web-2", "web-3", "web-4"]
active = ["web-1", "web-3"]

missing = list (    set (expected )            &                set (active )     )

print ( missing)
# Output: ['web-2', 'web-4'] (order may vary)

#Set subtraction - instantly yields items present in the first set but not the second.
