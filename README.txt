## Medians and Order Statistics & Elementary Data Structures

### Overview

The project focuses on the implementation and analysis of two selection algorithms—Median of Medians and Quick Select for finding the k-th smallest element in an unsorted array. In addition, it includes the implementation of several elementary data structures such as arrays, stacks, queues, singly linked lists, and rooted trees. The project covers the performance analysis, time complexity, space complexity, and trade-offs between using these data structures in different scenarios.

### Selection Algorithms

- Median of Medians: A deterministic selection algorithm that guarantees O(n) time complexity in the worst case. It divides the input array into smaller groups, selects the median of each group, and recursively narrows down the search for the k-th smallest element.
- Quickselect: A randomized selection algorithm that typically operates in O(n) expected time. It uses a random pivot to partition the array and recursively selects the k-th smallest element, but its worst-case time complexity can degrade to O(n^2) if poor pivots are repeatedly chosen.

### Elementary Data Structures

- Arrays: Implements basic operations like insertion, deletion, and access, using a list to store elements.
- Stacks: Implements stack operations such as push, pop, and peek, using arrays or linked lists for storage.
- Queues: Implements queue operations such as enqueue, dequeue, and peek, also using arrays or linked lists.
- Singly Linked Lists: Defines a list where each node contains data and a reference to the next node, supporting dynamic insertion and deletion.
- Rooted Trees: Defines a tree structure where each node holds a value and references to its children and siblings using linked lists.


### How to Run the Code

#### Prerequisites

- Python 3.x (any version of Python 3 should work)
- No additional libraries are required beyond Python's standard library.

### Part 1: Selection Algorithms

- The Median of Medians algorithm guarantees O(n) time complexity in the worst case due to its efficient partitioning strategy and pivot selection process. This approach ensures that the input array is divided into well-balanced partitions, avoiding the possibility of selecting extreme pivots. Although it may involve additional overhead, it provides predictable performance for selecting the k-th smallest element.
- The Quickselect algorithm, on the other hand, typically performs in O(n) time on average, but it can degrade to O(n^2) in the worst case if poor pivot choices are consistently made. In practice, Quickselect performs well for large datasets, as the worst-case scenario is relatively rare and often mitigated by random pivot selection.

### Part 2: Elementary Data Structures

- Arrays provide fast random access and are space-efficient, making them ideal for fixed-size datasets or scenarios where quick access to elements is required.
- Stacks and Queues can be efficiently implemented using either arrays or linked lists. Arrays are more efficient for static or infrequently resized data structures, while linked lists are more flexible for dynamic resizing.
- Singly Linked Lists allow for efficient insertion and deletion at the ends but require O(n) time for random access. They are useful for dynamic data that changes frequently.
- Rooted Trees implemented using linked lists efficiently manage hierarchical data and are well-suited for dynamic and flexible data storage, where nodes can grow or shrink based on changing relationships.

### Conclusion

The project demonstrates the practical applications of selection algorithms and elementary data structures. The deterministic and randomized algorithms each have their strengths, with the deterministic algorithm ensuring reliable performance in the worst case, while the randomized algorithm performs efficiently in most practical scenarios. Similarly, the choice between arrays and linked lists depends on specific requirements such as memory usage, speed, and flexibility. Understanding these trade-offs is key to selecting the right data structure and algorithm for solving real-world computational problems efficiently.