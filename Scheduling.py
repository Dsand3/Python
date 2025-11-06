# Shift availability collector and daily printout
# Days: Mon-Sun | Shifts: morning, night

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
SHIFTS = ["morning", "night"]

def yn(prompt):
    return input(prompt).strip().lower() in {"y", "yes", "1"}

def collect_person(name):
    print(f"\nEnter availability for {name}. Use y/n.")
    avail = {day: set() for day in DAYS}
    for day in DAYS:
        print(f"\n{day}:")
        for s in SHIFTS:
            if yn(f"  Available for {s}? (y/n): "):
                avail[day].add(s)
    return avail

def build_roster(people_availability):
    # roster[day][shift] -> set(names)
    roster = {day: {s: set() for s in SHIFTS} for day in DAYS}
    for name, avail in people_availability.items():
        for day, shifts in avail.items():
            for s in shifts:
                roster[day][s].add(name)
    return roster

def print_roster(roster):
    print("\n========== SHIFT AVAILABILITY ==========")
    for day in DAYS:
        print(f"\n{day}")
        for s in SHIFTS:
            names = sorted(roster[day][s])
            listing = ", ".join(names) if names else "— none —"
            print(f"  {s.title():8s}: {listing}")
    print("\n========================================")

def main():
    people_availability = {}
    print("Enter names to add availability. Press Enter with no name to finish.\n")
    while True:
        name = input("Name (blank to finish): ").strip()
        if not name:
            break
        people_availability[name] = collect_person(name)

    if not people_availability:
        print("No data entered.")
        return

    roster = build_roster(people_availability)
    print_roster(roster)

if __name__ == "__main__":
    main()