#A hospital emergency department receives patients with different levels of medical urgency. Patients with greater urgency must be attended to before less critical patients, irrespective of arrival time.
#Implement a priority queue for managing emergency patients. Each patient should contain: Patient ID, Patient Name and Emergency Level. Assume priority 1 represents the highest urgency and
#priority 3 the lowest.
#Requirements:
#1. Insert a patient with an assigned priority.
#2. Remove the highest-priority patient.
#3. Display all patients according to priority.
#4. If two patients have the same priority, serve them in their arrival order.
#5. Display the next patient to be served.
#6. Handle an empty priority queue


# Priority Queue for Hospital Emergency Department

# Empty list to store all patients
priority_queue = []

# Function to insert a patient
def insert_patient():

    patient_id = int(input("Enter Patient ID: "))
    patient_name = input("Enter Patient Name: ")
    priority = int(input("Enter Emergency Level (1-3): "))

    # Check whether priority is valid
    if priority < 1 or priority > 3:
        print("Invalid Emergency Level!")
        return

    # Store patient details in a dictionary
    patient = {
        "id": patient_id,
        "name": patient_name,
        "priority": priority
    }

    # Add patient at the end of the queue
    priority_queue.append(patient)

    print("Patient inserted successfully!")


# Function to remove highest-priority patient
def remove_patient():

    # Check whether queue is empty
    if len(priority_queue) == 0:
        print("Priority Queue is Empty!")
        return

    # Find patient with highest priority
    highest_index = 0

    for i in range(1, len(priority_queue)):

        if priority_queue[i]["priority"] < priority_queue[highest_index]["priority"]:
            highest_index = i

    # Remove that patient from the queue
    patient = priority_queue.pop(highest_index)

    print("Patient Served:")
    print("ID:", patient["id"])
    print("Name:", patient["name"])
    print("Priority:", patient["priority"])


# Function to display patients according to priority
def display_patients():

    if len(priority_queue) == 0:
        print("Priority Queue is Empty!")
        return

    # Sort by priority.
    # Python's sort is stable, so equal priorities
    # retain their original arrival order.
    sorted_queue = sorted(
        priority_queue,
        key=lambda patient: patient["priority"]
    )

    print("\nPatients in Priority Order:")

    for patient in sorted_queue:
        print(
            "ID:", patient["id"],
            "| Name:", patient["name"],
            "| Priority:", patient["priority"]
        )


# Function to display next patient to be served
def next_patient():

    if len(priority_queue) == 0:
        print("No patients waiting!")
        return

    highest_index = 0

    for i in range(1, len(priority_queue)):

        if priority_queue[i]["priority"] < priority_queue[highest_index]["priority"]:
            highest_index = i

    patient = priority_queue[highest_index]

    print("\nNext Patient to be Served:")
    print("ID:", patient["id"])
    print("Name:", patient["name"])
    print("Priority:", patient["priority"])


# Main menu
while True:

    print("\n--- HOSPITAL PRIORITY QUEUE ---")
    print("1. Insert Patient")
    print("2. Remove Highest Priority Patient")
    print("3. Display All Patients")
    print("4. Display Next Patient")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        insert_patient()

    elif choice == 2:
        remove_patient()

    elif choice == 3:
        display_patients()

    elif choice == 4:
        next_patient()

    elif choice == 5:
        print("Exiting Hospital Priority Queue!")
        break

    else:
        print("Invalid Choice!")
