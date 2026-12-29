import multiprocessing
import time 
import os

def SumCube(No):
    Sum = 0
    print("PID is :",os.getpid())
    for i in range(1,No+1):
        Sum = Sum + (i**3)
    
    return Sum

def main():
    print("PID of main process is :",os.getpid())
    start_time = time.perf_counter()
    Data = [10000000,2000000,300000000,40000000]
    Result = []

    Pobj = multiprocessing.Pool()

    Result = Pobj.map(SumCube,Data)

    Pobj.close()
    Pobj.join()    

    end_time = time.perf_counter()
    print(Result)
    print(f"Time required :{end_time-start_time:.4f}")

if __name__ == "__main__":
    main()