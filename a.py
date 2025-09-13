import matplotlib.pyplot as pt
import numpy as np
x1=np.array([106,118,129,96,900,280,150,189,200,91,712])
y1=np.array([178,148,929,16,290,250,190,19,220,21,912])

x2=np.array([96,108,789,981,876,874,120,958,157,902,190])
y2=np.array([110,890,280,679,579,467,929,278,180,180,267])

pt.scatter(x1,y1,color='b',label='Group 1')
pt.scatter(x2,y2,color='m',label='Group 2')
pt.xlabel('Height')
pt.ylabel('Weight')
pt.title('Height VS Weight')
pt.legend()
pt.grid()
pt.xticks(range(90,500,50))
pt.yticks(range(90,450,50))
pt.show