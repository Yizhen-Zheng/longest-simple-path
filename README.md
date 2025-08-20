### problem definition:

- This problem can be cassified as a longest simple path

### thinking process:

- we need to record visited nodes, current node
- a bitmask can store visited nodes more efficiently
  - pros: efficient for small node numbers(32, 64)
  - can be slow with growing digits, need special handling in other languages(e,g,an array of bitset)

### approaches:

#### DP:

- break down into subproblem: the max len ends at currrent node
- mask: has n digit, each digit represents a station ID(0 not visited,1 visited)
- in the db table, every node holds its maximum result when ends with it
