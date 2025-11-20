import numpy as np
import matplotlib.pyplot as plt

def perspective(points):
	u = points[:,0]/(points[:,2]+3)
	v = points[:,1]/(points[:,2]+3)
	return np.column_stack((u,v))


# six faces with four vertices each
points = np.array([
	[[-1, -1, -1], [+1, -1, -1], [+1, +1, -1], [-1, +1, -1]],
	[[-1, -1, +1], [+1, -1, +1], [+1, +1, +1], [-1, +1, +1]],
	[[-1, -1, -1], [-1, +1, -1], [-1, +1, +1], [-1, -1, +1]],
	[[+1, -1, -1],[+1, +1, -1],[+1, +1, +1],[+1, -1, +1]],
	[[-1, -1, -1],[-1, -1, +1],[+1, -1, +1],[+1, -1, -1]],
	[[-1, +1, -1],[-1, +1, +1],[+1, +1, +1],[+1, +1, -1]]])

# draw the faces
for i in range(6):
	points2d = perspective(points[i])
	plt.plot(points2d[:, 0], points2d[:, 1], "black", marker='o')

# display the plot
plt.show()