# pq.py
# An implementation of binary max-heap based priority queue
# Modified by: Tristan Crawford
# Please try to write this yourself without using an LLM.

def parent(i):
    return (i - 1) // 2

def left(i):
    return 2 * i + 1

def right(i):
    return 2 * i + 2

class PriorityQueue:
    def __init__(self):
        self.heap = []
    
    def __len__(self):
        return len(self.heap)
    
    def __repr__(self):
        return repr(self.heap)
    
    # What is the maximum value in the priority queue?
    # In other words, what is the next value that would be popped?
    # TIP: See pseudocode for HEAP-MAXIMUM in Introduction to Algorithm Chapter 6 page 163
    # NOTE: Our heap starts at 0, not 1
    def peek(self):
        if len(self.heap) == 0:
            raise IndexError("peek from empty prioty queue")
                return self.heap[0]
       

    # Put a new element into the priority queue
    # TIP: A combination of HEAP-INCREASE-KEY() and MAX-HEAP-INSERT()
    # in Intro to Algorithms Chapter 6; they set the last element to
    # -infinity; we will set our last element to *key*, and then float it up
    # as is done in HEAP-INCREASE-KEY()
    # NOTE: function parent() is defined at the top of this file
    # NOTE: our last element is at len(self.heap) - 1 after being appended to the list
    def push(self, key):
        self.heap.append(key))
        i = len(self.heap) - 1
        while i > 0 and self.heap[parent(i)] < self.heap[i]:
            p = parent(i)
            self.heap[p], self.heap[i] = self.heap[i], self.heap[p]
            i = p
        
    
    # Remove the next element (max element) in the heap and return it
    # TIP: See pseudocode in Introduction to Algorithm Chapter 6 page 163
    # for HEAP-EXTRACT-MAX()
    # NOTE: Our heap starts at 0, not 1
    # NOTE: Do not worry about contracting the size of the backing vector
    # after a pop.
    def pop(self):
        if len(self.heap) == 0:
            raise IndexError("pop from empty priority queue")
        biggest = self.heap[0]
        last = self.heap.pop()
        if len(self.heap) > 0:
            self.heap[0] = last
            self._max_heapify(0)
        return biggest
      
    
    # Push down the element at *i* to maintain the max-heap property
    # TIP: See pseudocode in Introduction to Algorithm Chapter 6 page 154
    # NOTE: functions left() and right() are defined at the top of this file
    def _max_heapify(self, i):
        n = len(self.heap)
        while True:
            l = left(i)
            r = right(i)
            largest = i
            if l < n and self.heap[l] > self.heap[largest]:
                largest = l
            if r < n and self.heap[r] > self.heap[largest]:
                largest = r
            if largest == i:
                break
            self.heap[i], self.heap[largest] = self.heap[largest], self.heap[i]
            i = largest
