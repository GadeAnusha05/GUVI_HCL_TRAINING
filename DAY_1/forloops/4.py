for i in range (0,2,-2):
    for j in range (2,0,-1):
        for k in range(0,1,-1):
            print(k)
        print(j)
    print(i)

    '''Step 1: Outer Loop (i)
range(0, 2, -2)


Start = 0

Stop = 2

Step = -2

👉 Since step is negative but start (0) is less than stop (2), the range is empty.
That means the outer loop never runs even once.

✅ Final Output

Because the outer loop doesn’t execute, nothing is printed.'''