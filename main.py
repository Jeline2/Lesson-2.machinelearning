#Example of binary classification task
from numpy import where
from collections import Counter
from sklearn.datasets import make_blobs
from matplotlib import pyplot
#Define dataset
x,y=make_blobs(n_samples=1000, centers=2, random_state=1)
#Summarize dataset shape
print(x.shape,y.shape)
#Summarize observation by class label
Counter=Counter(y)
print(Counter)
#Summarize the first few examples
for i in range(10):
    print(x[i],y[i])
    #plot the dataset and color the by class label
    for label,_ in Counter.items():
        row_ix=where(y==label)[0]
        pyplot.scatter(x[row_ix,0],x[row_ix,1],label=str(label))
pyplot.legend()
pyplot.show()
