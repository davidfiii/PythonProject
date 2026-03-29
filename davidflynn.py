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