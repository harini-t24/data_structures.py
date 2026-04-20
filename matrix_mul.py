r1=int(input("Enter no of rows of matrixA:"))
c1=int(input("Enter no of columns of matrixA:"))
r2=int(input("Enter no of rows of matrixB:"))
c2=int(input("Enter no of columns of matrixB:"))
if c1!=r2:
    print("Matrix multiplication is not possible")
    exit()
else:
    A=[]
    B=[]
    print("Enter elements of matrix A")
    for i in range(r1):
        row=[]
        for j in range(c1):
            num=int(input())
            row.append(num)
        A.append(row)
    print("Enter elements of matrix B")
    for i in range(r2):
        row=[]
        for j in range(c2):
            num=int(input())
            row.append(num)
        B.append(row)
    s=[[0 for j in range(c2)]for i in range(r1)]
    for i in range(r1):
        for j in range(c2):
            for k in range(c1):
                 s[i][j]+=A[i][k]*B[k][j]
    for i in range(r1):
        for j in range(c2):
            print(s[i][j],end=" ")
        print()
