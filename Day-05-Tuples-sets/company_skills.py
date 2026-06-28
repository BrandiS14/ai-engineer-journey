skills = set()

for i in range(5):
    skill = input("Enter your skill: ")
    skills.add(skill)
    
print("\nCompany Skills")
print("--------------")

for skill in skills:
    print(skill)



