#原始值
a = 18
b = 3.14
c = 2026

#把小数转化成整数和字符串
b_to_int = int(b)
b_to_str = str(b)
print(f"将3.14转化成整数为：{b_to_int}",type(b_to_int))
print("将3.14转化成字符串为：",b_to_str,type(b_to_str))

#把整数转化成小数和字符串
a_to_float = float(a)
a_to_str = str(a)
print("将18转化成整数为：",a_to_float,type(a_to_float))
print("将18转化成字符串为：",a_to_str,type(a_to_str))

#把字符串转化为小数和整数
c_to_int = int(c)
c_to_float = float(c)
print("将2026转化成整数为：",c_to_int,type(c_to_int))
print("将2026转化成小数为：",c_to_float,type(c_to_float))
