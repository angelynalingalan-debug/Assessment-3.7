def create_unique_letter_array(full_name: str) -> list[str]:
    unsorted_array = []
    for char in full_name.upper():
        # Exclude spaces and symbols; keep only A-Z letters
        if char.isalpha() and char not in unsorted_array:
            unsorted_array.append(char)
    return unsorted_array


def selection_sort(arr: list[str]) -> list[str]:
    sorted_arr = arr.copy()
    n = len(sorted_arr)

    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if sorted_arr[j] < sorted_arr[min_index]:
                min_index = j
        # Swap the found minimum element with the first unsorted element
        if min_index != i:
            sorted_arr[i], sorted_arr[min_index] = sorted_arr[min_index], sorted_arr[i]

    return sorted_arr


if __name__ == "__main__":
    full_name = "Angelyn Alingalan"

    # Two separate arrays: unsorted and sorted
    unsorted_array = create_unique_letter_array(full_name)
    sorted_array = selection_sort(unsorted_array)

    print("Full Name:", full_name)
    print("Unsorted Array (Unique Letters):", unsorted_array)
    print("Sorted Array (Selection Sort):  ", sorted_array)