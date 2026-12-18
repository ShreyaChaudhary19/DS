"""Practical 3: NumPy ndarray, dimensions, properties and indexing."""
import numpy as np


def main():
    zero_d = np.array(42)
    one_d = np.array([1, 2, 3, 4, 5])
    two_d = np.array([[1, 2, 3], [4, 5, 6]])
    three_d = np.array([
        [[1, 2, 3], [4, 5, 6]],
        [[7, 8, 9], [10, 11, 12]],
    ])

    arrays = [zero_d, one_d, two_d, three_d]
    print("0-D, 1-D, 2-D and 3-D arrays")
    for array in arrays:
        print("\nArray:\n", array)
        print("ndim:", array.ndim)
        print("shape:", array.shape)
        print("size:", array.size)
        print("dtype:", array.dtype)

    print("\n1-D indexing")
    print("First element:", one_d[0])
    print("Third + fourth:", one_d[2] + one_d[3])

    print("\n2-D indexing")
    print("Element at row 0, column 1:", two_d[0, 1])
    print("Element at row 1, column 2:", two_d[1, 2])


if __name__ == "__main__":
    main()
