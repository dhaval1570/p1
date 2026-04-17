import matplotlib.pyplot as plt

days = [1,2,3,4,5,6,7,8,9,10,11,12,13,14]

A = [22,24,26,28,30,32,34,36,38,40,38,36,34,32,20,28]
B = []
C = []

plt.stackplot(days, A, B, C, labels=['A','B','C'])

plt.legend(loc='upper left')
plt.title("Stream Graph Example")

plt.show()
