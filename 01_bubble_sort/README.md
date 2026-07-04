<h1 align="center">Bubble Sort</h1>

## Basic Idea of Bubble Sort

The basic idea of bubble sort is to compare adjacent elements multiple times during each pass through the array. Whenever a larger number appears before a smaller one, the two elements are swapped.

As a result, after one full pass, the largest element will have moved to the end of the array. After another pass, the second-largest element will also move toward the end.

This process resembles bubbles gradually rising to the surface of water, which is why the algorithm is called bubble sort.

## 冒泡排序的过程：
### 第一次遍历：
```text
[5, 3, 8, 1, 2]
    ↓
[3, 5, 8, 1, 2]
        &darr
[3, 5, 8, 1, 2]       
```