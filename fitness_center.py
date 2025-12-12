import sys
import abc

# ---------------- Utility Functions ----------------
class UtilityFunctions:
    @staticmethod
    def read_int(prompt, min_value=None, max_value=None):
        while True:
            try:
                value = int(input(prompt))
                if min_value is not None and value < min_value:
                    print(f"Please enter a value >= {min_value}")
                    continue
                if max_value is not None and value > max_value:
                    print(f"Please enter a value <= {max_value}")
                    continue
                return value
            except ValueError:
                print("Please enter a valid integer.")

    @staticmethod
    def read_nonempty(prompt):
        while True:
            value = input(prompt).strip()
            if value:
                return value
            print("Input cannot be empty.")

    @staticmethod
    def pause():
        input("\nPress Enter to continue...")

# ---------------- Entities ----------------
class Person(abc.ABC):
    def __init__(self, person_id, name):
        self.id = person_id
        self.name = name

    @abc.abstractmethod
    def __str__(self):
        pass

class Member(Person):
    def __init__(self, member_id, name, membership_type):
        super().__init__(member_id, name)
        self.membership_type = membership_type
        self.active = True
        self.balance = 0.0

    def deactivate(self):
        self.active = False

    def add_charge(self, amount):
        self.balance += amount

    def apply_payment(self, amount):
        self.balance -= amount

    def __str__(self):
        status = "Active" if self.active else "Inactive"
        return f"Member: {self.name} (ID: {self.id}) | {self.membership_type} | {status} | Balance ${self.balance:.2f}"

class Trainer(Person):
    def __init__(self, trainer_id, name, specialty, schedule=None):
        super().__init__(trainer_id, name)
        self.specialty = specialty
        self.schedule = schedule if schedule else []

    def __str__(self):
        return f"Trainer: {self.name} (ID: {self.id}) | Specialty: {self.specialty}"

class FitnessClass:
    def __init__(self, class_id, name, difficulty, capacity):
        self.id = class_id
        self.name = name
        self.difficulty = difficulty
        self.capacity = capacity
        self.enrolled_members = []

# ---------------- Fitness Center ----------------
class FitnessCenter:
    def __init__(self):
        self.members = []
        self.trainers = []
        self.classes = []
        self.next_member_id = 1
        self.next_trainer_id = 1
        self.next_class_id = 1

# -------- Members --------
    def add_member(self):
        print("\n=== Add New Member ===")
        name = UtilityFunctions.read_nonempty("Name: ")
        membership_type = input("Membership type (student/faculty/community): ").strip().lower()
        if membership_type not in ("student", "faculty", "community"):
            membership_type = "community"
        member = Member(self.next_member_id, name, membership_type)
        self.members.append(member)
        print(f"Member added with id {self.next_member_id}")
        self.next_member_id += 1

    def list_members(self, show_details=True):
        print("\n=== Members ===")
        if not self.members:
            print("No members found.")
        for member in self.members:
            if show_details:
                status = "Active" 
                if member.active: 
                    print(member)
            else:
                print(f"[{member.id}] {member.name}")

    def find_member_by_id(self, member_id):
        for m in self.members:
            if m.id == member_id:
                return m
        return None

    def deactivate_member(self):
        self.list_members(show_details=False)
        mid = UtilityFunctions.read_int("Enter member id to deactivate: ")
        member = self.find_member_by_id(mid)
        if not member:
            print("Member not found.")
            return
        if not member.active:
            print("Member is already inactive.")
            return
        member.deactivate()
        print(f"{member.name} is now inactive.")

    def add_charge_to_member(self):
        self.list_members(show_details=False)
        mid = UtilityFunctions.read_int("Enter member id to charge: ")
        member = self.find_member_by_id(mid)
        if not member:
            print("Member not found.")
            return
        try:
            amount = float(input("Charge amount: $"))
        except ValueError:
            print("Invalid amount.")
            return
        member.add_charge(amount)
        print(f"Added ${amount:.2f} to {member.name}'s balance.")

    def apply_payment_from_member(self):
        self.list_members(show_details=False)
        mid = UtilityFunctions.read_int("Enter member id: ")
        member = self.find_member_by_id(mid)
        if not member:
            print("Member not found.")
            return
        try:
            amount = float(input("Payment amount: $"))
        except ValueError:
            print("Invalid amount.")
            return
        member.apply_payment(amount)
        print(f"Recorded payment of ${amount:.2f} from {member.name}.")

# -------- Classes --------
    def create_class(self):
        print("\n=== Create Fitness Class ===")
        name = UtilityFunctions.read_nonempty("Class name: ")
        difficulty = input("Difficulty (beginner/intermediate/advanced): ").strip().lower()
        if difficulty not in ("beginner", "intermediate", "advanced"):
            difficulty = "beginner"
        capacity = UtilityFunctions.read_int("Capacity: ", min_value=1)
        fclass = FitnessClass(self.next_class_id, name, difficulty, capacity)
        self.classes.append(fclass)
        print(f"Fitness class created with id {self.next_class_id}")
        self.next_class_id += 1

    def list_classes(self, show_enrollment=True):
        print("\n=== Fitness Classes ===")
        if not self.classes:
            print("No classes found.")
        for c in self.classes:
            if show_enrollment:
                print(f"[{c.id}] {c.name} ({c.difficulty}, capacity {c.capacity}, enrolled {len(c.enrolled_members)})")
            else:
                print(f"[{c.id}] {c.name}")

    def find_class_by_id(self, class_id):
        for c in self.classes:
            if c.id == class_id:
                return c
        return None

    def enroll_member_in_class(self):
        self.list_members(show_details=False)
        mid = UtilityFunctions.read_int("Enter member id: ")
        member = self.find_member_by_id(mid)
        if not member or not member.active:
            print("Invalid member.")
            return

        self.list_classes(show_enrollment=False)
        cid = UtilityFunctions.read_int("Enter class id: ")
        fclass = self.find_class_by_id(cid)
        if not fclass:
            print("Class not found.")
            return
        if len(fclass.enrolled_members) >= fclass.capacity:
            print("Class is full.")
            return
        if member in fclass.enrolled_members:
            print("Member already enrolled.")
            return

        fclass.enrolled_members.append(member)
        print(f"Enrolled {member.name} in {fclass.name}")

        # Charge fee
        base_fee = 10.0
        if member.membership_type == "student":
            discounted_fee = base_fee * 0.5
        elif member.membership_type == "faculty":
            discounted_fee = base_fee * 0.75
        else:
            discounted_fee = base_fee
        member.add_charge(discounted_fee)
        print(f"Charged ${discounted_fee:.2f} for class.")

    def list_class_roster(self):
        self.list_classes(show_enrollment=False)
        cid = UtilityFunctions.read_int("Enter class id: ")
        fclass = self.find_class_by_id(cid)
        if not fclass:
            print("Class not found.")
            return
        print(f"\nRoster for {fclass.name}:")
        if not fclass.enrolled_members:
            print("No members enrolled.")
            return
        for member in fclass.enrolled_members:
            print(member)

    # -------- Trainers --------
    def add_trainer(self):
        print("\n=== Add Trainer ===")
        name = UtilityFunctions.read_nonempty("Trainer name: ")
        specialty = UtilityFunctions.read_nonempty("Specialty: ")
        schedule = []
        print("Enter trainer availability (blank to stop):")
        while True:
            slot = input("Availability: ").strip()
            if not slot:
                break
            schedule.append(slot)
        trainer = Trainer(self.next_trainer_id, name, specialty, schedule)
        self.trainers.append(trainer)
        print(f"Trainer added with id {self.next_trainer_id}")
        self.next_trainer_id += 1

    def list_trainers(self, show_schedule=True):
        print("\n=== Trainers ===")
        if not self.trainers:
            print("No trainers found.")
        for t in self.trainers:
            if show_schedule:
                schedule_str = ", ".join(t.schedule) if t.schedule else "No availability"
                print(f"[{t.id}] {t.name} - {t.specialty} (Schedule: {schedule_str})")
            else:
                print(f"[{t.id}] {t.name}")

    # -------- Reporting --------
    def show_summary_report(self):
        print("\n=== Summary Report ===")
        print(f"Total members: {len(self.members)}")
        print(f"Active members: {sum(1 for m in self.members if m.active)}")
        print(f"Total outstanding balance: ${sum(m.balance for m in self.members):.2f}")

        print("\nClasses:")
        for c in self.classes:
            print(f"- {c.name} ({c.difficulty}): {len(c.enrolled_members)}/{c.capacity} enrolled")

        print("\nTrainers:")
        for trainer in self.trainers:
            print(trainer)

    # -------- Menus --------
    def member_menu(self):
        while True:
            print("\n=== Member Menu ===")
            print("1. Add member")
            print("2. List members")
            print("3. Deactivate member")
            print("4. Add charge")
            print("5. Record payment")
            print("6. Back")
            choice = UtilityFunctions.read_int("Choice: ", 1, 6)
            if choice == 1: self.add_member()
            elif choice == 2: self.list_members()
            elif choice == 3: self.deactivate_member()
            elif choice == 4: self.add_charge_to_member()
            elif choice == 5: self.apply_payment_from_member()
            elif choice == 6: break
            UtilityFunctions.pause()

    def classes_menu(self):
        while True:
            print("\n=== Classes Menu ===")
            print("1. Create class")
            print("2. List classes")
            print("3. Enroll member")
            print("4. Show roster")
            print("5. Back")
            choice = UtilityFunctions.read_int("Choice: ", 1, 5)
            if choice == 1: self.create_class()
            elif choice == 2: self.list_classes()
            elif choice == 3: self.enroll_member_in_class()
            elif choice == 4: self.list_class_roster()
            elif choice == 5: break
            UtilityFunctions.pause()

    def trainer_menu(self):
        while True:
            print("\n=== Trainer Menu ===")
            print("1. Add trainer")
            print("2. List trainers")
            print("3. Back")
            choice = UtilityFunctions.read_int("Choice: ", 1, 3)
            if choice == 1: self.add_trainer()
            elif choice == 2: self.list_trainers()
            elif choice == 3: break
            UtilityFunctions.pause()

    def main_menu(self):
        while True:
            print("\n=== Campus Fitness Center Management ===")
            print("1. Manage members")
            print("2. Manage classes")
            print("3. Manage trainers")
            print("4. Show summary report")
            print("5. Exit")
            choice = UtilityFunctions.read_int("Choice: ", 1, 5)
            if choice == 1: self.member_menu()
            elif choice == 2: self.classes_menu()
            elif choice == 3: self.trainer_menu()
            elif choice == 4: 
                self.show_summary_report()
                UtilityFunctions.pause()
            elif choice == 5:
                print("Goodbye!")
                sys.exit(0)

# ---------------- Main ----------------
if __name__ == "__main__":
    fitness_center = FitnessCenter()
    fitness_center.main_menu()