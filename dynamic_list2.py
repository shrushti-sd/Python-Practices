def summation(values):
    print("values from summation function :",values)


def main():
    data = []
    size = int(input("Enter no. of elements"))

    print("please enter the elements :")

    for i in range(size):
        No= int(input())
        data.append(No)

    summation(data)


if __name__ == "__main__":
    main()