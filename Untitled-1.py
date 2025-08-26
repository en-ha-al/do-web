import numpy as np

# إنشاء مصفوفة
array = np.array([1, 2, 3, 4, 5])

# حساب المتوسط
mean = np.mean(array)
print(f"متوسط المصفوفة: {mean}")

# إنشاء مصفوفة عشوائية
random_array = np.random.rand(3, 3)
print("مصفوفة عشوائية:\n", random_array)