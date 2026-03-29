# COMP1D – US Masters Leaderboard Management System
# Core Functionality: Options 1–4, 8

#OPTION 1
def read_file(filename):
    gID, gName, gPar, gRound, Status = [], [], [], [], []

    try:
        f = open(filename, "r")
        for line in f:
            line = line.strip()
            if line != "":
                parts = line.split(",")
                if len(parts) == 5:
                    gID.append(int(parts[0]))
                    gName.append(parts[1])
                    gPar.append(int(parts[2]))
                    gRound.append(int(parts[3]))
                    Status.append(int(parts[4]))
        f.close()
    except FileNotFoundError:
        print(f"Error: {filename} not found. Starting with empty lists.")
    return gID, gName, gPar, gRound, Status

def view_leaderboard(golferID, golferName, scorePar, roundNum, cutStatus):

    print(f"\n{'ID':<6} {'Player':<20} {'Par':<6} {'Rd':<4} {'Status'}")
    print("-" * 45)
    for i in range(len(golferID)):
        par_val = scorePar[i]

        par_str = f"+{par_val}" if par_val > 0 else str(par_val)
        emoji = "\U0001F601" if cutStatus[i] == 1 else "\U00002639\U0000FE0F"

        print(f"{golferID[i]:<6} {golferName[i]:<20} {par_str:<6} {roundNum[i]:<4} {emoji}")

# OPTION 2

def delete_record(golferID, golferName, scorePar, roundNum, cutStatus):
    try:
        target = int(input("\nEnter Golfer ID to delete: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        return
    if target in golferID:
        idx = golferID.index(target)
        print("Deleting:", golferName[idx])
        golferID.pop(idx)
        golferName.pop(idx)
        scorePar.pop(idx)
        roundNum.pop(idx)
        cutStatus.pop(idx)
        print("Record deleted.")
    else:
        print("Golfer ID not found.")

#OPTION 3
def add_record(golferID, golferName, scorePar, roundNum, cutStatus):
    try:
        new_id = int(input("\nEnter new Golfer ID: "))
    except ValueError:
        print("Invalid ID.")
        return

    if new_id in golferID:
        print("Error: Golfer ID already exists.")
        return

    new_name = input("Enter Golfer Name: ")

    try:
        new_par = int(input("Enter Score Relative To Par: "))
    except ValueError:
        print("Invalid score.")
        return
    golferID.append(new_id)
    golferName.append(new_name)
    scorePar.append(new_par)
    roundNum.append(2)
    cutStatus.append(1)
    print(f"Golfer '{new_name}' added successfully.")

#OPTION 4:
def update_cut_status(golferID, golferName, cutStatus):
    try:
        target = int(input("Enter Golfer ID: "))
    except:
        print("Invalid input.")
        return

    if target not in golferID:
        print("Golfer ID not found.")
        return

    idx = golferID.index(target)

    if cutStatus[idx] == 1:
        print(golferName[idx], "has made the cut.")
    else:
        print(golferName[idx], "has missed the cut.")

    choice = input("Change status? (y/n): ")

    if choice.lower() == "y":
        if cutStatus[idx] == 1:
            cutStatus[idx] = 0
        else:
            cutStatus[idx] = 1
        print("Cut status updated.")
    else:
        print("No change made.")

#  OPTION 8:
def save_to_file(filename, golferID, golferName, scorePar, roundNum, cutStatus):

        f = open(filename, "w")
        for i in range(len(golferID)):
            line = f"{golferID[i]},{golferName[i]},{scorePar[i]},{roundNum[i]},{cutStatus[i]}\n"
            f.write(line)
        f.close()
        print("Data saved successfully.")
#MAIN
def main():

   filename = "masters_data.csv"

   golferID, golferName, scorePar, roundNum, cutStatus = read_file(filename)


   choice = ""
   while choice != "8":
        print("\n--- US MASTERS MENU ---")
        print("1. View Leaderboard")
        print("2. Delete Record")
        print("3. Add Record")
        print("4. Update Cut Status")
        print("8. Save & Quit")

        choice = input("Enter choice: ")

        if choice == "1":
            view_leaderboard(golferID, golferName, scorePar, roundNum, cutStatus)
        elif choice == "2":
            delete_record(golferID, golferName, scorePar, roundNum, cutStatus)
        elif choice == "3":
            add_record(golferID, golferName, scorePar, roundNum, cutStatus)
        elif choice == "4":
            update_cut_status(golferID, golferName, cutStatus)

        elif choice == "8":
            save_to_file(filename, golferID, golferName, scorePar, roundNum, cutStatus)
            print("Goodbye!")
        else:
            print("Invalid choice, please try again.")
if __name__ == '__main__':
    main()