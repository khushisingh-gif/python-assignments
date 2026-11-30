# Assignment 11: Scatter plot using matplotlib
import matplotlib
matplotlib.use("Agg")          # remove this line to display the window on your PC
import matplotlib.pyplot as plt

hours_studied = [1, 2, 3, 4, 5, 6, 7, 8]
marks_scored  = [35, 45, 50, 58, 65, 72, 80, 88]

plt.scatter(hours_studied, marks_scored, color="red", marker="o")
plt.title("Study Hours vs Marks")
plt.xlabel("Hours Studied")
plt.ylabel("Marks Scored")
plt.grid(True)
plt.savefig("scatter.png")
plt.show()
print("Scatter plot created and saved as scatter.png")
