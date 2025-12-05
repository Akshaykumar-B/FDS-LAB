import numpy as np
import matplotlib.pyplot as plt
bar=0.25
fig, ax = plt.subplots(figsize=(12, 8))
it=[12,3,6,9,15]
ece=[28,3,4,23,10]
cse=[12,34,55,23,11]
br1=np.arange(len(it))
br2=[x+bar for x in br1]
br3=[x+bar for x in br2]
plt.bar(br1,it,color='orange',width=bar,label='IT',edgecolor='grey')
plt.bar(br2,ece,color='purple',width=bar,label='ECE',edgecolor='grey')
plt.bar(br3,cse,color='brown',width=bar,label='CSE',edgecolor='grey')
plt.xlabel('Branches',fontsize=15,fontweight='bold')
plt.ylabel('Number of Students',fontsize=15,fontweight='bold')
plt.xticks([r+bar for r in range(len(it))],['2016','2017','2018','2019','2020'])
#lt.title('Number of Students in different Branches',fontsize=20,fontweight='bold') 
plt.legend()
plt.show()