# **Python Practice: Space Complexity Analysis**

**Difficulty:** Beginner to Intermediate\
**Topic:** Space Complexity (Big O Notation)\
**Total Questions:** 5\
**Objective:** Analyze Python programs and identify their space complexity.

## **Instructions**

- Read each Python program carefully.
- Focus on the **additional memory used by the program** as input size increases.
- Consider auxiliary space (extra memory used by the algorithm).
- Assume integer variables and other primitive variables occupy constant space.
- Select the correct option.
- Do not execute the programs.

## **Question 1: Constant Space**

**What is the space complexity of the following Python program?**

```python
def calculate(n):
    total = 0

    for i in range(n):
        total += i

    return total

calculate(10)
```

**Options:**

- A) O(1)
- B) O(n)
- C) O(n²)
- D) O(log n)

## **Question 2: Creating a List**

**What is the space complexity of the following Python program?**

```python
def calculate(n):
    numbers = []

    for i in range(n):
        numbers.append(i)

    return numbers

calculate(10)
```

**Options:**

- A) O(1)
- B) O(log n)
- C) O(n)
- D) O(n²)

## **Question 3: Nested Loops**

**What is the space complexity of the following Python program?**

```python
def calculate(n):
    total = 0

    for i in range(n):
        for j in range(n):
            total += i + j

    return total

calculate(10)
```

**Options:**

- A) O(n)
- B) O(n²)
- C) O(1)
- D) O(log n)

## **Question 4: Creating a Two-Dimensional List**

**What is the space complexity of the following Python program?**

```python
def calculate(n):
    matrix = []

    for i in range(n):
        row = []

        for j in range(n):
            row.append(j)

        matrix.append(row)

    return matrix

calculate(5)
```

**Options:**

- A) O(n)
- B) O(log n)
- C) O(n²)
- D) O(1)

## **Question 5: Multiple Lists**

**What is the space complexity of the following Python program?**

```python
def calculate(n):
    first = []
    second = []

    for i in range(n):
        first.append(i)

    for j in range(n * n):
        second.append(j)

    total = 0

    return total

calculate(10)
```

**Options:**

- A) O(n)
- B) O(n²)
- C) O(n³)
- D) O(1)

## **Answer Sheet**

| Question | Your Answer |
| -------- | ----------- |
| 1        |             |
| 2        |             |
| 3        |             |
| 4        |             |
| 5        |             |
