import tkinter as tk

skills_list = ["python","java","html","sql","machine learning","communication","c"]

def analyze():
    resume_text = resume_entry.get("1.0", tk.END).lower()
    job_skills = job_entry.get().lower().split(",")

    found_skills = []
    for skill in skills_list:
        if skill in resume_text:
            found_skills.append(skill)

    matched = []
    missing = []

    for skill in job_skills:
        skill = skill.strip()
        if skill in found_skills:
            matched.append(skill)
        else:
            missing.append(skill)

    score = (len(matched)/len(job_skills))*100

    result_label.config(text=f"Matched: {matched}\nMissing: {missing}\nScore: {score:.2f}%")

root = tk.Tk()
root.title("Smart Resume Analyzer")

tk.Label(root,text="Enter Required Job Skills (comma separated)").pack()
job_entry = tk.Entry(root,width=50)
job_entry.pack()

tk.Label(root,text="Paste Resume Text").pack()
resume_entry = tk.Text(root,height=10,width=50)
resume_entry.pack()

tk.Button(root,text="Analyze Resume",command=analyze).pack()

result_label = tk.Label(root,text="")
result_label.pack()

root.mainloop()