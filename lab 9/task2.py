# Define a class named sru_student
class sru_student:
    """
    A class to represent a student at SRU.
    Attributes:
        name (str): The name of the student.
        roll_no (str): The roll number of the student.
        hostel_status (str): The hostel status of the student ('Yes' or 'No').
        fee_paid (bool): Indicates whether the student's fee has been paid.
    Methods:
        __init__(name, roll_no, hostel_status):
            Initializes the sru_student object with name, roll number, and hostel status.
            Sets fee_paid to False by default.
        fee_update(status):
            Updates the fee_paid status for the student.
        display_details():
            Prints the student's details including name, roll number, hostel status, and fee payment status.
    """
    # Initialize the attributes of the class
    def __init__(self, name, roll_no, hostel_status):
        self.name = name  # Store student's name
        self.roll_no = roll_no  # Store student's roll number
        self.hostel_status = hostel_status  # Store hostel status (Yes/No)
        self.fee_paid = False  # Track if fee is paid, default is False

    # Method to update the fee status
    def fee_update(self, status):
        self.fee_paid = status  # Update fee_paid attribute with given status

    # Method to display student details
    def display_details(self):
        print(f"Name: {self.name}")  # Print student's name
        print(f"Roll No: {self.roll_no}")  # Print student's roll number
        print(f"Hostel Status: {self.hostel_status}")  # Print hostel status
        print(f"Fee Paid: {self.fee_paid}")  # Print fee payment status

# Example usage:
student1 = sru_student("Rahul", "SRU123", "Yes")  # Create a student object
student1.fee_update(True)  # Update fee status to True (paid)
student1.display_details()  # Display all details of the student