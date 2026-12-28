# LeetCode Solutions

Practice repo for learning DSA by solving problems together — not by watching lectures.

## How a session works
1. Pick the next problem in order (below).
2. Talk through the approach first — pattern, brute force, then the better idea.
3. Write the code in the problem folder, run the tests in `solution.py`.
4. Fill in `notes.md` after solving: approach in your own words, time/space complexity, what tripped you up.
5. Push with a commit like `solve: two-sum (hash map)`.

## Order (from the DSA starter guide — 8 stages)
- **Stage 1 — Hash Map:** Two Sum, Contains Duplicate, Valid Anagram, Group Anagrams, Top K Frequent Elements, Longest Consecutive Sequence — done
- **Stage 2 — Two Pointers / Sliding Window:** Longest Substring Without Repeating Characters, Valid Palindrome, Two Sum II, Container With Most Water, 3Sum, Best Time to Buy and Sell Stock, 3Sum Closest done; more to come
- **Stage 3 — Binary Search:** Binary Search, Search Insert Position, First Bad Version, Search a 2D Matrix, Find Minimum in Rotated Sorted Array, Search in Rotated Sorted Array, Find Peak Element, Find First and Last Position, Koko Eating Bananas, Capacity To Ship Packages Within D Days, Sqrt(x), Minimum Number of Days to Make m Bouquets, Find the Smallest Divisor Given a Threshold, Peak Index in a Mountain Array, Single Element in a Sorted Array, Guess Number Higher or Lower, Find Smallest Letter Greater Than Target, Valid Perfect Square, Search in Rotated Sorted Array II, Search a 2D Matrix II, Time Based Key-Value Store, Split Array Largest Sum, Median of Two Sorted Arrays done; more to come
- **Stage 6 — Stack/Queue:** Valid Parentheses, Implement Queue using Stacks, Daily Temperatures, Min Stack, Evaluate Reverse Polish Notation, Car Fleet done; more to come
- **Stage 4 — Linked List:** Reverse Linked List, Linked List Cycle, Merge Two Sorted Lists, Remove Nth Node From End of List, Middle of the Linked List, Palindrome Linked List, Intersection of Two Linked Lists, Remove Duplicates from Sorted List done; more to come
- Also done along the way: Add Two Numbers (Linked List), Longest Palindromic Substring (Strings), Product of Array Except Self (Array), Maximum Subarray (Array)
- Later stages follow the guide: Trees/Graphs, Heap/Backtracking/DP.

## Layout
Each problem lives in its own folder: `<topic>/<number>-<slug>/`
- `README.md` — problem statement, examples, constraints, hints (no solution)
- `solution.py` — function signature + runnable tests, solution to be filled in
- `notes.md` — approach + complexity, filled in after solving

## Progress
- [x] Two Sum (Hash Map) — solved 2026-11-14, accepted 66/66, 0 ms
- [x] Add Two Numbers (Linked List) — solved 2026-11-23, accepted, 3 ms
- [x] Longest Substring Without Repeating Characters (Sliding Window) — solved 2026-11-23, accepted, 209 ms
- [x] Longest Palindromic Substring (Strings) — solved 2026-11-23, accepted, 248 ms
- [x] Contains Duplicate (Hash Map) — solved 2026-11-23, accepted, 17 ms
- [x] Valid Anagram (Hash Map) — solved 2026-11-24, accepted 56/56, 14 ms
- [x] Group Anagrams (Hash Map) — solved 2026-11-25, accepted 130/130, 12 ms
- [x] Top K Frequent Elements (Hash Map) — solved 2026-11-25, accepted 26/26, 10 ms
- [x] Longest Consecutive Sequence (Hash Map) — solved 2026-11-25, accepted 85/85, 43 ms
- [x] Valid Parentheses (Stack) — solved 2026-11-26, accepted 103/103, 0 ms
- [x] Implement Queue using Stacks (Stack) — solved 2026-11-26, accepted 23/23, 0 ms
- [x] Valid Palindrome (Two Pointers) — solved 2026-11-26, accepted 492/492, 9 ms
- [x] Two Sum II (Two Pointers) — solved 2026-11-28, accepted 26/26, 7 ms
- [x] Container With Most Water (Two Pointers) — solved 2026-11-28, accepted 65/65, 58 ms
- [x] 3Sum (Two Pointers) — solved 2026-11-28, accepted 316/316, 650 ms
- [x] Best Time to Buy and Sell Stock (Sliding Window) — solved 2026-11-28, accepted 213/213, 40 ms
- [x] 3Sum Closest (Two Pointers) — solved 2026-11-29, accepted 110/110, 353 ms
- [x] Product of Array Except Self (Array) — solved 2026-11-29, accepted 25/25, 18 ms
- [x] Maximum Subarray (Array) — solved 2026-11-29, accepted 210/210, 38 ms
- [x] Daily Temperatures (Stack) — solved 2026-12-01, accepted 48/48, 101 ms
- [x] Min Stack (Stack) — solved 2026-12-01, accepted 46/46, 265 ms
- [x] Evaluate Reverse Polish Notation (Stack) — solved 2026-12-01, accepted 24/24, 2 ms
- [x] Binary Search (Binary Search) — solved 2026-12-02, accepted 47/47, 0 ms
- [x] Search Insert Position (Binary Search) — solved 2026-12-02, accepted 68/68, 0 ms
- [x] First Bad Version (Binary Search) — solved 2026-12-02, accepted 24/24, 41 ms
- [x] Search a 2D Matrix (Binary Search) — solved 2026-12-03, accepted 133/133, 0 ms
- [x] Find Minimum in Rotated Sorted Array (Binary Search) — solved 2026-12-03, accepted 150/150, 0 ms
- [x] Search in Rotated Sorted Array (Binary Search) — solved 2026-12-03, accepted 198/198, 1 ms
- [x] Find Peak Element (Binary Search) — solved 2026-12-04, accepted 79/79, 0 ms
- [x] Find First and Last Position of Element in Sorted Array (Binary Search) — solved 2026-12-04, accepted 88/88, 0 ms
- [x] Koko Eating Bananas (Binary Search) — solved 2026-12-04, accepted 130/130, 177 ms
- [x] Capacity To Ship Packages Within D Days (Binary Search) — solved 2026-12-05, accepted 90/90, 230 ms
- [x] Sqrt(x) (Binary Search) — solved 2026-12-05, accepted 1019/1019, 0 ms
- [x] Minimum Number of Days to Make m Bouquets (Binary Search) — solved 2026-12-05, accepted 95/95, 323 ms
- [x] Find the Smallest Divisor Given a Threshold (Binary Search) — solved 2026-12-06, accepted 71/71, 167 ms
- [x] Peak Index in a Mountain Array (Binary Search) — solved 2026-12-06, accepted 44/44, 0 ms
- [x] Single Element in a Sorted Array (Binary Search) — solved 2026-12-06, accepted 18/18, 0 ms
- [x] Guess Number Higher or Lower (Binary Search) — solved 2026-12-07, accepted 25/25, 42 ms
- [x] Find Smallest Letter Greater Than Target (Binary Search) — solved 2026-12-07, accepted 167/167, 0 ms
- [x] Valid Perfect Square (Binary Search) — solved 2026-12-07, accepted 72/72, 0 ms
- [x] Search in Rotated Sorted Array II (Binary Search) — solved 2026-12-08, accepted 286/286, 0 ms
- [x] Search a 2D Matrix II (Binary Search) — solved 2026-12-08, accepted 130/130, 201 ms
- [x] Time Based Key-Value Store (Binary Search) — solved 2026-12-08, accepted 56/56, 192 ms
- [x] Split Array Largest Sum (Binary Search) — solved 2026-12-10, accepted 35/35, 4 ms
- [x] Median of Two Sorted Arrays (Binary Search) — solved 2026-12-10, accepted 2099/2099, 3 ms
- [x] Car Fleet (Stack) — solved 2026-12-10, accepted 50/50, 144 ms
- [x] Reverse Linked List (Linked List) — solved 2026-12-11, accepted 28/28, 0 ms
- [x] Linked List Cycle (Linked List) — solved 2026-12-11, accepted 29/29, 46 ms
- [x] Merge Two Sorted Lists (Linked List) — solved 2026-12-11, accepted 208/208, 0 ms
- [x] Remove Nth Node From End of List (Linked List) — solved 2026-12-11, accepted 208/208, 0 ms
- [x] Middle of the Linked List (Linked List) — solved 2026-12-12, accepted 36/36, 0 ms
- [x] Palindrome Linked List (Linked List) — solved 2026-12-12, accepted 93/93, 41 ms
- [x] Intersection of Two Linked Lists (Linked List) — solved 2026-12-12, accepted 41/41, 108 ms
- [x] Remove Duplicates from Sorted List (Linked List) — solved 2026-12-12, accepted 168/168, 0 ms
- [x] Swap Nodes in Pairs (Linked List) — solved 2026-12-13, accepted 55/55, 0 ms
- [x] Rotate List (Linked List) — solved 2026-12-13, accepted 232/232, 0 ms
- [x] Reorder List (Linked List) — solved 2026-12-13, accepted 12/12, 2 ms
- [x] Reverse Linked List II (Linked List) — solved 2026-12-13, accepted 44/44, 0 ms
- [x] Copy List with Random Pointer (Linked List) — solved 2026-12-14, accepted 19/19, 55 ms
- [x] Sort List (Linked List) — solved 2026-12-14, accepted 30/30, 176 ms
- [x] LRU Cache (Linked List) — solved 2026-12-14, accepted 23/23, 41 ms
- [x] Reverse Nodes in k-Group (Linked List) — solved 2026-12-14, accepted 62/62, 0 ms
- [x] Invert Binary Tree (Trees) — solved 2026-12-15, accepted 77/77, 0 ms
- [x] Maximum Depth of Binary Tree (Trees) — solved 2026-12-15, accepted 40/40, 3 ms
- [x] Diameter of Binary Tree (Trees) — solved 2026-12-15, accepted 106/106, 5 ms
- [x] Balanced Binary Tree (Trees) — solved 2026-12-15, accepted 228/228, 4 ms
- [x] Same Tree (Trees) — solved 2026-12-16, accepted 68/68, 0 ms
- [x] Subtree of Another Tree (Trees) — solved 2026-12-16, accepted 185/185, 73 ms
- [x] Lowest Common Ancestor of a Binary Search Tree (Trees) — solved 2026-12-16, accepted 31/31, 71 ms
- [x] Binary Tree Level Order Traversal (Trees) — solved 2026-12-16, accepted 35/35, 1 ms
- [x] Validate Binary Search Tree (Trees) — solved 2026-12-17, accepted 87/87, 1 ms
- [x] Kth Smallest Element in a BST (Trees) — solved 2026-12-17, accepted 94/94, 0 ms
- [x] Binary Tree Right Side View (Trees) — solved 2026-12-17, accepted 217/217, 0 ms
- [x] Construct Binary Tree from Preorder and Inorder Traversal (Trees) — solved 2026-12-18, accepted 203/203, 1 ms
- [x] Binary Tree Maximum Path Sum (Trees) — solved 2026-12-18, accepted 97/97, 10 ms
- [x] Serialize and Deserialize Binary Tree (Trees) — solved 2026-12-18, accepted 53/53, 86 ms
- [x] Count Good Nodes in Binary Tree (Trees) — solved 2026-12-18, accepted 63/63, 130 ms
- [x] Path Sum (Trees) — solved 2026-12-19, accepted 118/118, 1 ms
- [x] Minimum Depth of Binary Tree (Trees) — solved 2026-12-20, accepted 53/53, 62 ms
- [x] Binary Tree Paths (Trees) — solved 2026-12-20, accepted 209/209, 0 ms
- [x] Merge Two Binary Trees (Trees) — solved 2026-12-20, accepted 182/182, 1 ms
- [x] Two Sum IV - Input is a BST (Trees) — solved 2026-12-27, accepted 423/423, 5 ms
- [x] Univalued Binary Tree (Trees) — solved 2026-12-27, accepted 72/72, 0 ms
- [x] Convert BST to Greater Tree (Trees) — solved 2026-12-28, accepted 215/215, 2 ms
- [x] Trim a Binary Search Tree (Trees) — solved 2026-12-28, accepted 78/78, 1 ms
