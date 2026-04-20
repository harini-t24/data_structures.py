n=input("Enter a string").split(" ")
d={"store":"shop","car":"bike"}
for i in n:
   if i in d:
      i=d[i]
      print(i,end=" ")
   else:
      print(i,end=" ")
