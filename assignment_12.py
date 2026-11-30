# Assignment 12: Line graph using matplotlib
import matplotlib
matplotlib.use("Agg")          # remove this line to display the window on your PC
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales  = [200, 240, 310, 280, 350, 400]

plt.plot(months, sales, color="green", marker="o", linestyle="-")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales (in units)")
plt.grid(True)
plt.savefig("line_graph.png")
plt.show()
print("Line graph created and saved as line_graph.png")
