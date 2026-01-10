# 进程类（创建进程）
class PCB:
    def __init__(self, name, arrive_time):
        self.name = name
        self.arrive_time = arrive_time
    pass

# 后备作业队列（外存队列）
OuterWorkQueue = []

# 进程队列
PCBQueue = []

input_info = input("请输入作业信息，包括作业名及到达时间（用逗号分隔），多作业间用空格分隔：")
InputWorkQueue = input_info.split(" ")
for info in InputWorkQueue :
    info_list = info.split(",")
    OuterWorkInfo = {
        'name' : info[0],
        'arrive' : int(info[1])
    }
    OuterWorkQueue.append(OuterWorkInfo)
print(OuterWorkQueue)
