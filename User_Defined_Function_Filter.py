def CheckEven(No):
    return (No%2==0)

def filterX(Task,Elements):                #comes parameter from (checkeven = task) and (data = elements)
    Result = []

    for No in Elements:
        Ret = Task(No)                     

        if (Ret == True):
            Result.append(No)

    return Result

def main():
    Data = [1,2,3,4,5,6]

    print("Input Data :",Data)

    FData = list(filterX(CheckEven,Data))
    print("Data after filter :",FData)
    

if __name__==" __main__":
    main()