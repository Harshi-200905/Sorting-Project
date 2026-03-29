
import random
import time
import sys

# maximum recursion depth
sys.setrecursionlimit(10**7)

# -----------------------------
# Sorting Algorithms
# -----------------------------
def insertion_sort(lst):
    # TODO: implement insertion sort
    #tracks how much work each algorithm does
    comparisons = 0
    movements = 0
    for i in range(1, len(lst)):
        key = lst[i]
        j = i-1
        
        while j>=0 and lst[j] > key:
            comparisons +=1
            lst[j+1] = lst[j]
            movements+=1
            j-=1
        comparisons +=1
        lst[j+1] = key
        movements +=1
    return comparisons, movements   


def selection_sort(lst):
    # TODO: implement selection sort
    comparisons = 0
    movements = 0
    n = len(lst)
    
    for i in range(n-1):
        min_index = i
        
        for j in range(i+1, n):
            comparisons +=1
            if lst[j] < lst[min_index]:
                min_index = j
                
        if min_index != i:
            #swaps two values in one line since they count as movements
            lst[i], lst[min_index] = lst[min_index], lst[i] 
            movements +=1
    return comparisons, movements


def bubble_sort(lst):
    # TODO: implement bubble sort
    comparisons = 0
    movements = 0
    n = len(lst)
    
    for i in range(n):
        swapped = False
        for j in range(0, n-i-1):
            comparisons +=1
            if lst[j]>lst[j+1]:
                lst[j], lst[j+1] = lst[j+1], lst[j]
                movements +=1
                swapped = True
        #stops algorithm early if already sorted
        if not swapped:
            break
    return comparisons, movements


def merge_sort(lst):
    # TODO: implement merge sort
    comparisons = 0
    movements = 0
    if len(lst)<=1:
        return lst, comparisons, movements
    mid = len(lst)//2
    left_result = merge_sort(lst[:mid])
    right_result = merge_sort(lst[mid:])
    left = left_result[0]
    right = right_result[0]
    comparisons +=left_result[1]+right_result[1]
    movements +=left_result[2]+right_result[2]
    
    result = []
    i=0
    j=0
    while i < len(left) and j<len(right):
        comparisons +=1
        if left[i] <= right[j]:
            result.append(left[i])
            movements +=1
            i+=1
        else:
            result.append(right[j])
            movements +=1
            j+=1
    while i<len(left):
        result.append(left[i])
        movements +=1
        i +=1
    while j<len(right):
        result.append(right[j])
        movements +=1
        j+=1
    return result, comparisons, movements
        

def quick_sort(lst, low, high):
    # TODO: implement quick sort
    comparisons =0
    movements =0
    
    if low< high:
        #chooses last element because as pivot because it affects how balanced the splits are
        pivot = lst[high]
        i=low-1
        for k in range(low, high):
            comparisons +=1
            if lst[k]<=pivot:
                i+=1
                lst[i], lst[k] = lst[k],lst[i]
                movements+=1
        lst[i+1],lst[high]=lst[high],lst[i+1]
        movements+=1
        left_cmp, left_mov = quick_sort(lst, low, i)
        right_cmp, right_mov=quick_sort(lst, i+2, high)
        comparisons += left_cmp + right_cmp
        movements +=left_cmp + right_mov
    return comparisons, movements
        
def quick_sort_wrapper(lst):
    return quick_sort(lst, 0, len(lst)-1)

# -----------------------------
# Test List Generators
# -----------------------------
def generate_lists(n):
    # TODO: generate different list types
    in_order=list(range(1, n+1))
    reverse_order = list(range(n, 0,-1))
    almost_order = list(range(1, n+1))
    
    if n >2:
        almost_order[1], almost_order[2] = almost_order[2], almost_order[1]
    random_order = list(range(1, n+1))
    random.shuffle(random_order)
    return in_order, reverse_order, almost_order, random_order

# -----------------------------
# Main Experiment
# -----------------------------

# TODO: implement main
n = 10
sizes = [10,100,1000,10000]
algorithms = [
    ("Insertion Sort", insertion_sort),
    ("Selection Sort", selection_sort),
    ("Bubble Sort", bubble_sort),
    ("Merge Sort", merge_sort),
    ("Quick Sort", quick_sort_wrapper)
    ]
for n in sizes:
    print(f"\n===== LIST SIZE: {n} =====")
    in_order, reverse_order, almost_order, random_order = generate_lists(n)
    list_types = [("In Order", in_order), ("Reverse Order", reverse_order), ("Almost Order", almost_order), ("Random Order", random_order)]

    for item in list_types:
        list_name = item[0]
        lst = item[1]
        print(f"\n--- Input Type: {list_name} ---")
        for algo in algorithms:
            algo_name = algo[0]
            algo_func = algo[1]
            #Makes a copy so each algorithm gets the same list
            temp=[]
            for value in lst:
                temp.append(value)
            #Mesures how long each algorithm takes to run     
            start=time.time()
            result=algo_func(temp)
            end=time.time()
            if algo_name =="Merge Sort":
                comparisons = result[1]
                movements = result[2]
            else:
                comparisons = result[0]
                movements = result[1]
            #Formats output clearly
            print(algo_name, "| Comparisons:", comparisons,"| Movements:", movements, "|Time:", round(end-start,4), "s")