import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

x=[1,2,4]
y=[5,6,7]
#plt.plot(x,y, label="2x",color="red",linewidth=2,marker="*",markersize=10,linestyle="--")
#or
#short hand property [color][marker][label]
plt.plot(x,y,"b^--",label="2x")

#line number 2
x2=np.arrange(0,4.5,0.5)
plt.plot

plt.title("first graph",fontdict={"fontname":"Comic Sans MS","fontsize":20})
plt.xlabel("x axis")
plt.ylabel("y axis")

plt.xticks([0,1,3,4,6])#no to be display on x axis

plt.show()