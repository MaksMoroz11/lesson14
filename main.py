import csv

#
# def read_file(name):
#     with open(name, 'r') as f:
#         lines = f.readlines()
#         info = []
#         for line in lines:
#             if len(line) == 0: continue
#             points_count = line.count(',')
#             if points_count > 0:
#                 last_idx = 0
#                 values = []
#                 for i in range(points_count+1):
#                     point_idx = line.find(',')
#                     values.append(line[last_idx:] if point_idx == -1 else line[last_idx:point_idx])
#                     last_idx = point_idx
#                 info.append(values)
#             else:
#                 info.append(line)
#     return info
#
#
# def write_file(name, info):
#     with open(name, 'w') as f:
#         goal_text = ""
#         for line in info:
#             text = ""
#             for obj in line:
#                 str_obj = str(obj)
#                 text += (str_obj if text == "" else "," + str_obj)
#             goal_text += text + '\n'
#         f.write(goal_text)
#     return goal_text


if __name__ == '__main__':
    user_repository = UserRepository('user.csv')
    # print(read_file('user.csv'))
    # print(write_file('user.csv', [['Tom', 41], ['Tom', 41], ['Tom', 41]]))