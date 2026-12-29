def CheckEven(No):
    return (No%2==0)

def Increment(No):
    return No+1

def Addition(A,B):
    return A+B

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
        

def main():
    Data = [1,2,3,4,5,6,7,8,9]

    print("Input Data :",Data)

    FData = list(filterX(CheckEven,Data))   #2,4,6,8
    print("Data after filter :",FData)

    MData = list(MapX(Increment,FData))      #3,5,7,9
    print("Data after map :",FData)

    RData = ReduceX(Addition,MData)
    print("Data after Reduce :",RData)
    

if __name__ == "__main__":
    main()