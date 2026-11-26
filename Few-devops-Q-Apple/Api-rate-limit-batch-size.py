nodes = ["node-1", "node-2", "node-3", "node-4", "node-5", "node-6", "node-7"]
batch_size = 3

batches = [nodes[i : i + batch_size] for i in range(0, len(nodes), batch_size)]

print(batches)
# Output: [['node-1', 'node-2', 'node-3'], ['node-4', 'node-5', 'node-6'], ['node-7']]