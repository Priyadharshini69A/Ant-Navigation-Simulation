import matplotlib.pyplot as plt

x=[0]
y=[0]

for i in range(20):
    x.append(x[-1]+1)
    y.append(y[-1]+0.5)

for i in range(20):
    x.append(x[-1]-1)
    y.append(y[-1]-0.5)


plt.plot(x,y)
plt.scatter(0,0)
plt.show()
