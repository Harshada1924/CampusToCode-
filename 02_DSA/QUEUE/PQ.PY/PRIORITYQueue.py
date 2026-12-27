class PriorityQueue:
    def __init__(self):
        self.queue=[]

    # Insert patient
    def enqueue(self,pid,name,priority):
        patient=(priority,pid,name)
        self.queue.append(patient)
        self.queue.sort(key=lambda x:x[0])
        print("Patient Added")

    # Serve highest priority patient
    def dequeue(self):
        if len(self.queue)==0:
            print("Queue Empty")
        else:
            p=self.queue.pop(0)
            print("Served Patient:",p[1],p[2])

    # Display patients
    def display(self):
        if len(self.queue)==0:
            print("Queue Empty")
        else:
            for p in self.queue:
                print("ID:",p[1],"Name:",p[2],"Priority:",p[0])

    # Search patient
    def search(self,pid):
        for p in self.queue:
            if p[1]==pid:
                print("Patient Found:",p[2],"Priority:",p[0])
                return
        print("Patient Not Found")

    # Count patients
    def count(self):
        print("Total Patients:",len(self.queue))


# Main Program
q=PriorityQueue()

while True:
    print("\n1.Add Patient  2.Serve Patient")
    print("3.Display  4.Search  5.Count  6.Exit")
    ch=int(input("Enter choice: "))

    if ch==1:
        pid=int(input("Enter Patient ID: "))
        name=input("Enter Name: ")
        priority=int(input("Enter Priority (1-3): "))
        if priority not in [1,2,3]:
            print("Invalid Priority")
        else:
            q.enqueue(pid,name,priority)

    elif ch==2:
        q.dequeue()

    elif ch==3:
        q.display()

    elif ch==4:
        pid=int(input("Enter Patient ID: "))
        q.search(pid)

    elif ch==5:
        q.count()

    elif ch==6:
        break

    else:
        print("Invalid Choice")