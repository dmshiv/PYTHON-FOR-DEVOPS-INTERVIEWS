#Q

env1 = ["auth", "payment", "order"]
env2 = ["payment", "shipping", "order"]

common = list (       set (env1 )            &             set  (env2   )        )
print(common)
# Output: ['payment', 'order'] (order may vary)

#Converting both lists to sets and using the bitwise AND operator & does intersection instantly.
