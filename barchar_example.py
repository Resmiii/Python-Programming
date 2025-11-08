import matplotlib.pyplot as plt

categories = ["Math", "Science", "English", "History", "Geography"]
scores = [88, 92, 88, 75, 85]

plt.bar(categories,scores,color = "orange")
plt.xlabel("Subjects")
plt.ylabel("Scores")
plt.title("Exams scores by subjcts")

plt.grid()
plt.show()