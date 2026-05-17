import numpy as np

data = np.array([12, 15, 14, 18, 20, 22, 21, 19, 24, 26])

print("元データ:", data)
print("最大値:", np.max(data))
print("最小値:", np.min(data))

def moving_average(x, window=3):
    result = []
    for i in range(len(x)):
        if i < window - 1:
            result.append(None)
        else:
            result.append(np.mean(x[i-window+1:i+1]))
    return result

print("移動平均:", moving_average(data))

prediction = np.mean(data[-3:])
print("次の予測値:", prediction)