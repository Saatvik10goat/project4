print("================================")
print("   SCHOOL CLUB MEMBER BADGE     ")
print("================================")

# ---------- PART 1: member details ----------
member_name=input("Enter your name: ")
member_club=input("Enter your club: ")

# ---------- PART 2: data types ----------
member_number = 8
points = 9.5
is_active = True

print(type(member_number))
print(type(points))
print(type(is_active))

# ---------- PART 2: data types ----------
badge_code = member_name[:3] + member_club[-1] + str(member_number)
print(badge_code)
# ---------- PART 4: final badge ----------
print("===== CLUB BADGE =====")
print("Member: " + member_name)
print("Club: " + member_club)
print("Code: " + badge_code)
print("Points: " + str(points) + " | Active: " + str(is_active))
