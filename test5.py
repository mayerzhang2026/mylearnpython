import numpy as np

result_2 = np.arange(24).reshape(2, 3, 4)   # 形状 (2,3,4)
print(result_2.shape,result_2.ndim)
result_2_r = np.arange(8).reshape(2,1,4) # 形状 (2,1,4)
print(result_2_r.shape,result_2_r.ndim)
print(result_2.shape,result_2.ndim)
# result = np.c_[result_2,result_2_r]
result = np.concatenate((result_2, result_2_r), axis=1)
# result_r = np.r_[result_2,result_2_r]

print(f"result_2:\n{result_2},\nresult_2_r:\n{result_2_r}")