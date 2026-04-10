# def minimal(l):
#     max = l[0]
#     for i in l:
#         if i > max:
#             max=i
#
#     print(max)
#
#
# num1=[2.5,796,8,96,5000]
# minimal(num1)

#
# def jup_san(list):
#     jup=[]
#
#     for i in  list:
#         if i%2==0:
#             jup.append(i)
#     return jup
#
# print(jup_san([12,88,6,99,104]))










# def max_san(list):
#     return max(list)
# num1=[2.5,796,8,96,500]
# print(max_san(num1))


#
# num2=[2,1,82,99,33]
# minimal(num2)
#
# num3=[1,2,3,4,5,0]
# minimal(num3)

# #
# def pol(n):
#     if n%2==0:
#         return "Жуп"
#     else:
#         return "Так"
#
# print(pol(15))
# print(pol(100))
# print(pol(200))
# print(pol(300))
# print(pol(407))


# def a(list):
#     resilt=[]
#     for item in list:
#         if item%2==0:
# #             resilt.append(item)
# #     return resilt
# #
# # print(a([1,2,3.22,65,10]))
#
# #
# def check_number(number):
#     # Жуп же так экенин текшерүү
#     if number % 2 == 0:
#         print("Жуп сан")
#     else:
#         print("Так сан")
# # сан онбу же тесрпи же 0
#     if number > 0:
#         print("Оң сан")
#     elif number < 0:
#         print("Терс сан")
#     else:
#         print("Нөл")
#
# check_number(10)

# check_number(10)
#
# check_number(-10)





#
# def sum(a,b):
#     return a+b,a-b
#
# print(sum(1,2))



# def arithmetic(a,b,operator):
#     if operator == '+':
#         return a+b
#     elif operator == '-':
#         return a-b
#     elif operator == '*':
#         return a*b
#     elif operator == '/':
#         if b !=0:
#             return a/b
#         else:
#             return "Нолго болгонго болбойт"
#     else:
#         return "Белгисиз оператор"
#
# print(arithmetic(1,2,'+'))
# print(arithmetic(8,2,'-'))
# print(arithmetic(1,2,'*'))
# print(arithmetic(8,0,'/'))
# print(arithmetic(1,2,'%'))









# def age(a):
#     if a < 0:
#         return "Ката"
#     elif a < 18:
#         return "Несовершеннолетний"
#     else:
#         return "Совершеннолетний"
# print(age(20))