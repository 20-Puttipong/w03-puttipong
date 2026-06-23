# Insert list todo= สิ่งที่ต้องทำ
todo_list = []
todo_list.append("ทำงานบ้าน")
todo_list.append("workout")
todo_list.append("Gaming")

# print(todo_list)
# more_tasks=["cleaning","shopping","cooking"]
# todo_list.extend(more_tasks)
# print(todo_list)

todo_list.insert(1,"sleeping")
todo_list.extend(["Gaming"])
todo_list.append("ทำงานบ้าน")
print(todo_list)