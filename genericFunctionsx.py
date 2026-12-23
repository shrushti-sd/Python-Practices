def addition(No1,No2):
    Result = None 
    Result = No1 + No2
    return Result

def main():
    Ans = addition(10,11)
    print(Ans)

    Ans = addition(10.2,11.5)
    print(Ans)

    Ans = addition("jai","ganesh")
    print(Ans)

if __name__ == "__main__":
    main()