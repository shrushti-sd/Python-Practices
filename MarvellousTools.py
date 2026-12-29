def filterX(Task,Elements):                #comes parameter from (checkeven = task) and (data = elements)
    Result = []

    for No in Elements:
        Ret = Task(No)                     

        if (Ret == True):
            Result.append(No)

    return Result

def MapX(Task,Elements):
    Result = []
    
    for No in Elements:
        Ret = Task(No)
        Result.append(Ret)
    return Result


#[3,5,7,9]
def ReduceX(Task,Elements):
    Ret = 0
    for No in Elements:
        Ret = Task(Ret,No)
    return Ret