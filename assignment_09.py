# Assignment 9: Create a histogram
import matplotlib
matplotlib.use("Agg")          # remove this line to display the window on your PC
import matplotlib.pyplot as plt

marks = [35, 42, 47, 51, 55, 56, 58, 60, 61, 63, 64, 65, 67, 68, 70,
         72, 73, 75, 78, 80, 82, 85, 88, 90, 94]

plt.hist(marks, bins=6, color="skyblue", edgecolor="black")
plt.title("Histogram of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Number of Students")
plt.savefig("histogram.png")
plt.show()
print("Histogram created and saved as histogram.png")
