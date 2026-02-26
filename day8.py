'''
import numpy as np
a=[1,2,3,4,]
b=[5,6,7,8,]
result = [a[i]+b[i] for i in range(len(a))]
#print(result)
array = np.array([5,7,9,11])
#print(array)
array = np.array([[1,2,3],[4,5,6],[7,8,9]])
#print(array[:, 1:2])#star row:end row,start column:end column
#print(array[:, 2:3])
#print(array[0:1, :])


#print(np.arange(10))
#print(array[array>2 ])
print(array.view())

import numpy as np

def mean(arr):
    return np.sum(arr) / float(len(arr))

def variance(arr):
    mean_value = mean(arr)
    return np.sum((arr - mean_value) ** 2) / float(len(arr))

arr = np.array([1, 2, 3, 4, 5])

#print("Mean:", mean(arr))
#print("Variance:", variance(arr))
'''
'''
import numpy as np
np.random.seed(42)
scores = np.random.randint(50, 101, size=(5, 3))
subject_means = scores.mean(axis=0)
centered_scores = scores - subject_means
print("Original Scores:\n", scores)
print("\nSubject-wise Means:\n", subject_means)
print("\nCentered Scores (after broadcasting):\n", centered_scores)
'''
import numpy as np
data = np.arange(24)
reshaped_data = data.reshape(4, 3, 2)
final_data = reshaped_data.transpose(0, 2, 1)
print("Final shape:", final_data.shape)
print("\nFinal array:\n", final_data)




