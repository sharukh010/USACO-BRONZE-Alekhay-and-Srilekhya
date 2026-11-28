# **USACO Python Problem: Speeding Tickets**

**Difficulty:** Beginner to Intermediate

## **Problem Statement**

Always the troublemaker, Bessie the cow has stolen Farmer John's tractor and taken off down the road!

The road is exactly 100 miles long. Bessie drives the entire length of the road before ultimately being pulled over by a police officer.

The road is divided into **N segments**, each described by a positive integer length in miles and an integer speed limit in the range 1–100 miles per hour.

Bessie's journey is also divided into **M segments**. Each segment describes the number of miles she travels and the speed at which she drives.

The lengths of all road segments add up to exactly 100 miles. Similarly, the lengths of all Bessie's journey segments also add up to exactly 100 miles.

### **New Rule: Speeding Tickets**

Whenever Bessie drives faster than the speed limit of the road she is currently travelling on, she receives **one speeding ticket for that portion of the road**.

For this problem:

- If Bessie drives within the speed limit, she receives no ticket.
- If Bessie exceeds the speed limit, she receives one speeding ticket.
- If she continues speeding across multiple road segments, she receives a separate ticket for each road segment where she exceeds the speed limit.
- If Bessie's journey segment overlaps multiple road segments and she exceeds the speed limit in each, she receives a separate ticket for each speeding portion.

**Your task is to determine the total number of speeding tickets Bessie receives during her 100-mile journey.**

## **Input Format**

The first line contains two integers `N` and `M`, representing the number of road segments and Bessie's journey segments.

The next `N` lines each contain two integers:

- Length of the road segment.
- Speed limit of that segment.

The next `M` lines each contain two integers:

- Length of Bessie's journey segment.
- Speed at which Bessie drives.

## **Output Format**

Print a single integer representing the total number of speeding tickets Bessie receives.

## **Sample Input**

```
3 3
40 75
50 35
10 45
40 76
20 30
40 40
```

## **Sample Output**

```
2
```

## **Sample Explanation**

The road consists of:

| Distance     | Speed limit |
| ------------ | ----------- |
| 0–40 miles   | 75          |
| 40–90 miles  | 35          |
| 90–100 miles | 45          |

Bessie's journey:

| Distance     | Bessie's speed |
| ------------ | -------------- |
| 0–40 miles   | 76             |
| 40–60 miles  | 30             |
| 60–100 miles | 40             |

She receives:

1. **First ticket:** From mile 0 to mile 40, she drives at 76 mph while the speed limit is 75 mph.
2. **Second ticket:** From mile 60 to mile 90, she drives at 40 mph while the speed limit is 35 mph.

Therefore, the total number of speeding tickets is **2**.

**Important:** Count each continuous speeding portion within an individual road segment as one ticket, regardless of how many miles Bessie drives above the speed limit during that portion.