# Smart Resume Analyzer

# Predefined skills
skills_list = [
    "python", "java", "sql", "machine learning",
    "communication", "html", "css", "c", "c++"
]

job_input = input("Enter required job skills (comma separated): ").lower()
job_skills = job_input.split(",")
job_skills = [skill.strip() for skill in job_skills]

with open("resume.txt", "r") as file:
    resume = file.read().lower()

# Find skills in resume
found_skills = []
for skill in skills_list:
    if skill in resume:
        found_skills.append(skill)

# Compare with job skills
matched = []
missing = []

for skill in job_skills:
    if skill in found_skills:
        matched.append(skill)
    else:
        missing.append(skill)

# Calculate score
score = (len(matched) / len(job_skills)) * 100

print("\n------ RESUME ANALYSIS ------")

print("\nSkills Found:")
for skill in found_skills:
    print("- " + skill)

print("\nMatched Skills:")
for skill in matched:
    print("- " + skill)

print("\nMissing Skills (Improve these):")
for skill in missing:
    print("- " + skill)

print("\nFinal Match Score:", round(score, 2), "%")

# Suggestion
if score < 50:
    print("\nSuggestion: Improve your skills to match the job better!")
else:
    print("\nGood match! You are suitable for this role.")