#学生信息录入
list1=['张三','李中','小六','王五','天九','郉几']
list2=['吴昕','田久','郉几','袁蓝','小六']
union=list(set(list1+list2))
student_age={}
print("学生名单：",union)
for i in union:
    while True:
        try:
            print("学生姓名：",i)
            age=int(input(f"请输入{i}年龄："))
            if 0<age<=120:
                student_age[i]=age
                break
            else:
                print("年龄范围输入错误，请重新输入")
        except ValueError:
            print("输入无效，请输入一个整数。")
print("\n本次录入完毕。")
print("学生录入结果：",student_age)
