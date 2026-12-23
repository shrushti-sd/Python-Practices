import marvellous_list

def main():
    data = []
    size = int(input("Enter no. of elements :"))

    print("please enter the elements :")

    for i in range(size):
        No= int(input())
        data.append(No)

    answer = marvellous_list.summation(data)
    print("summation is : ",answer)

if __name__ == "__main__":
    main()