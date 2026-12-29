def CheckEven(No):
    return (No%2==0)

def Increment(No):
    return No+1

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
        

def main():
    Data = [1,2,3,4,5,6]

    print("Input Data :",Data)

    FData = list(filterX(CheckEven,Data))
    print("Data after filter :",FData)

    MData = list(MapX(Increment,FData))
    print("Data after map :",FData)
    

if __name__==" __main__":
    main()