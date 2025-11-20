# Zusammenarbeit mit folgenden Teilnehmern:

import numpy as np
import matplotlib.pyplot as plt

def circle(n):
	a = np.empty(n*2, dtype=np.float64)
	a = a.reshape(n, 2)
	for k in range(0, n):
		x = np.cos(2 * np.pi * k / n)
		y = np.sin(2 * np.pi * k / n)
		a[k] = np.array([x, y])
	return a
		

print(circle(10))	

def ellipse(n):
	b = np.empty(n*2, dtype=np.float64)
	b = b.reshape(n, 2)
	for k in range(0, n):
		x = np.cos(2 * np.pi * k / n)
		y = np.sin(2 * np.pi * k / n)
		b[k] = np.array([x*3, y/2])
	return b

def drawPolygon(x):
	y = np.append(x, [x[0]], axis=0)
	plt.plot(y[:, 0], y[:, 1], "black", linestyle='-', marker='o')
	
drawPolygon(circle(50))
drawPolygon(ellipse(50))
plt.show()
