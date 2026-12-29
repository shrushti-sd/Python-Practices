def Add(A,B):                              #serial processing
    Ans = A+B
    print("Addition is :",Ans)

def Sub(A,B):
    Ans = A-B
    print("Substarction is :",Ans)

def main():
    print("Main thread started ")

    Add(11,10)
    Sub(11,10)

    print("Main thread terminated ")

if __name__ == "__main__":
    main()