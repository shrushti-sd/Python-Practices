def summation(values):
    sum = 0
    for x in values:
        sum = sum + x
    
    return sum 

def main():
    data = []
    size = int(input("Enter no. of elements :"))

    print("please enter the elements :")

    for i in range(size):
        No= int(input())
        data.append(No)

    answer = summation(data)
    print("summation is : ",answer)

if __name__ == "__main__":
    main()