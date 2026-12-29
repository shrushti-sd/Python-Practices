import time
import multiprocessing

def SumEven(No):
    Sum = 0
    print("SumEven thread started")
    for i in range(2,No,2):
        Sum = Sum+i

    print("Sum of even elements :",Sum)

def SumOdd(No):
    Sum = 0
    print("SumOdd thread started")
    for i in range(1,No,2):
        Sum = Sum+i

    print("Sum of odd elements :",Sum)

def main():
    print("Main thread started...")
    start_time = time.perf_counter()

    T1 = multiprocessing.Process(target=SumEven,args=(90000000,))
    T2 =multiprocessing.Process(target=SumOdd,args=(90000000,))

    T1.start()
    T2.start()

    T1.join()
    T2.join()

    end_time = time.perf_counter()

    print(f"Time required : {end_time-start_time:.4f}")
    print("Main thread terminated...")

if __name__ == "__main__":
    main()