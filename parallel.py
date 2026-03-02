import numpy as np
from multiprocessing import Pool, cpu_count
import time

def multiply_row(args):
    row, B = args
    return np.dot(row, B)

if __name__ == "__main__":

    N = 500

    A = np.random.rand(N, N)
    B = np.random.rand(N, N)

    start = time.time()

    with Pool(cpu_count()) as p:
        result = p.map(multiply_row, [(A[i], B) for i in range(N)])

    result = np.array(result)

    end = time.time()

    print("Waktu eksekusi paralel:", end - start, "detik")