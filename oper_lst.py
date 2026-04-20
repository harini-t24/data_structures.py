lst=list(map(int,input("Enter list elements: ").split()))
print("\n1.Maximum")
print("2.Minimum")
print("3.Slice")
print("4.Count Occurence")
print("5.First occurence")
print("6.Exit")
choice=int(input("Enter your choice: "))
if choice==1:
    print("Maximum value:",max(lst))
elif choice==2:
    print("Minimum value:",min(lst))
elif choice==3:
    s=int(input("Enter start index"))
    e=int(input("Enter end index"))
    print("Sliced list:",lst[s:e])
elif choice==4:
    item=int(input("Enter item to count:"))
    print("Counted list:",lst.count(item))
elif choice==5:
    item=int(input("Enter item to find:"))
    if item in lst:
        print("First occurence index:",lst.index(item))
    else:
        print("Item not found")
elif choice==6:
        exit(0)
else:
        print("Invalid choice")
