import numpy as np
import multiprocessing as mp
import time

def multiply_row(args):
    row, B = args
    return np.dot(row, B)

if __name__ == "__main__":
    size = 300
    A = np.random.randint(1, 10, (size, size))
    B = np.random.randint(1, 10, (size, size))

    start = time.time()
    serial_result = np.dot(A, B)
    print("Serial selesai:", time.time() - start)

    start = time.time()
    pool = mp.Pool(mp.cpu_count())
    parallel_result = pool.map(multiply_row, [(row, B) for row in A])
    pool.close()
    pool.join()

    parallel_result = np.array(parallel_result)
    print("Parallel selesai:", time.time() - start)

    print("Hasil sama:", np.allclose(serial_result, parallel_result))