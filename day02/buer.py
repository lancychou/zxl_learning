# 1. 比较运算：右边被求值，存的是结果
result1 = 10 > 5
print(result1)        # True

# 2. 字符串：带引号，原样保存文本
result2 = "10 > 5"
print(result2)        # 10 > 5

# 3. 直接在 print 里比较：同样先求值再打印
print(10 > 5)         # True
