# Name: Sam Mock
# OSU Email: Mocks@oregonstate.edu
# Course: CS261 - Data Structures
# Assignment: 6
# Due Date: 6/5/2025
# Description: HashMap


from a6_include import (DynamicArray, LinkedList,
                        hash_function_1, hash_function_2, SLNode, HashEntry)


class HashMap:
    def __init__(self,
                 capacity: int = 11,
                 function: callable = hash_function_1) -> None:
        """
        Initialize new HashMap that uses
        separate chaining for collision resolution
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        self._buckets = DynamicArray()

        # capacity must be a prime number
        self._capacity = self._next_prime(capacity)
        for _ in range(self._capacity):
            self._buckets.append(LinkedList())

        self._hash_function = function
        self._size = 0

    def __str__(self) -> str:
        """
        Override string method to provide more readable output
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        out = ''
        for i in range(self._buckets.length()):
            out += str(i) + ': ' + str(self._buckets[i]) + '\n'
        return out

    def _next_prime(self, capacity: int) -> int:
        """
        Increment from given number and the find the closest prime number
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        if capacity % 2 == 0:
            capacity += 1

        while not self._is_prime(capacity):
            capacity += 2

        return capacity

    @staticmethod
    def _is_prime(capacity: int) -> bool:
        """
        Determine if given integer is a prime number and return boolean
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        if capacity == 2 or capacity == 3:
            return True

        if capacity == 1 or capacity % 2 == 0:
            return False

        factor = 3
        while factor ** 2 <= capacity:
            if capacity % factor == 0:
                return False
            factor += 2

        return True

    def get_size(self) -> int:
        """
        Return size of map
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        return self._size

    def get_capacity(self) -> int:
        """
        Return capacity of map
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        return self._capacity

    # ------------------------------------------------------------------ #

    def put(self, key: str, value: object) -> None:
        """
        Calculates the hash value of a key and inserts a key/value pair into the table of the hash map

        :param key: The key of the pair to be inserted
        :param value: The value of the pair inserted
        """

        # Inserts the pair into the hashmap, calls method to resize if load value is too high
        if self.table_load()>=1:
            self.resize_table(self._capacity*2)
        hash_val = self._hash_function(key)
        location = hash_val%self._capacity
        bucket = self._buckets[location]
        if bucket.length() != 0:
            for node in bucket:
                if node.key == key:
                    node.value = value
                    return
        bucket.insert(key, value)
        self._size += 1

    def resize_table(self, new_capacity: int) -> None:
        """
        Resizes the table of the hashmap

        :param new_capacity: The new capacity of the resized table
        """

        # Adjusts the new_capacity until it's large enough and a prime, then resizes the table to that capacity
        if new_capacity < 1:
            return None
        if new_capacity < self._size:
            if self._is_prime(new_capacity) is False:
                new_capacity = self._next_prime(new_capacity)
            while new_capacity < self._size:
                new_capacity = self._next_prime(new_capacity*2)
        if self._is_prime(new_capacity) is True:
            prime_capacity = new_capacity
        else:
            prime_capacity = self._next_prime(new_capacity)
        new_map = DynamicArray()
        index = 0
        while index < prime_capacity:
            new_map.append(LinkedList())
            index += 1

        # Rehashes all values from the original table into the new table and makes the new table the hashmap array
        index = 0
        while index < self._capacity:
            if self._buckets[index].length() != 0:
                for node in self._buckets[index]:
                    hash_val = self._hash_function(node.key)
                    location = hash_val % prime_capacity
                    bucket = new_map[location]
                    bucket.insert(node.key, node.value)
                index += 1
            else:
                index += 1
        self._buckets = new_map
        self._capacity = prime_capacity

    def table_load(self) -> float:
        """
        Returns the table load of the hashmap

        :return float: The table load of the hashmap
        """

        # Calculates and returns table load
        return self._size/self._capacity

    def empty_buckets(self) -> int:
        """
        Returns the number of empty buckets in the table

        :return int: the number of empty buckets
        """

        # Counts the number of empty buckets in the table and returns that value
        index = 0
        empty_buckets = 0
        while index < self._buckets.length():
            if self._buckets[index].length() == 0:
                empty_buckets += 1
            index += 1
        return empty_buckets

    def get(self, key: str) -> object:
        """
        Finds a key in the hashmap and returns the value

        :param key: The key to be searched for

        :return object: The value paired with the key or None if the key isn't there
        """

        # Finds the key if it's there and returns the paired value, returns None if key isn't present
        hash_val = self._hash_function(key)
        location = hash_val%self._capacity
        bucket = self._buckets[location]
        if bucket.length() == 0:
            return None
        else:
            for node in bucket:
                if node.key == key:
                    return node.value
                if node.next is None:
                    return None

    def contains_key(self, key: str) -> bool:
        """
        Searches for key and returns True if it's present or False if it's not

        :param key: The key being searched for

        :return bool: True if it's found, False otherwise
        """

        # Searches for the key and returns True if it finds it or False if it doesn't
        hash_val = self._hash_function(key)
        location = hash_val%self._capacity
        bucket = self._buckets[location]
        if bucket.length() == 0:
            return False
        else:
            for node in bucket:
                if node.key == key:
                    return True
                if node.next is None:
                    return False

    def remove(self, key: str) -> None:
        """
        Removes a node from the hashmap

        :param key: The key of the node to be removed
        """

        # Removes the node and reduces the size of the hashmap if the node was present and removed
        hash_val = self._hash_function(key)
        location = hash_val % self._capacity
        bucket = self._buckets[location]
        if bucket.remove(key) is True:
            self._size -= 1

    def get_keys_and_values(self) -> DynamicArray:
        """
        Creates an array of all pairs in the table

        :return DynamicArray: The array of all pairs
        """

        # Creates an array and places all pairs from the hashmap into it
        key_and_values = DynamicArray()
        index = 0
        while index < self._capacity:
            if self._buckets[index].length() != 0:
                for node in self._buckets[index]:
                    key_and_values.append((node.key, node.value))
            index += 1
        return key_and_values

    def clear(self) -> None:
        """
        Clears the hashmap
        """

        index = 0
        # Goes over the array and sets all the indexes to an empty linked list
        while index < self._capacity:
            if self._buckets[index].length() != 0:
                self._buckets[index] = LinkedList()
            index += 1
        self._size = 0

def find_mode(da: DynamicArray) -> tuple[DynamicArray, int]:
    """
    Uses a hashmap to determine the mode in a dynamic array

    :param da: The dynamic array for the mode to be found in

    :return tuple: A dynamic array of the mode value(s) and how many times they occur
    """

    # Puts all the values from the dynamic array into a hashmap as keys and the number of times they occur as the value
    map = HashMap()
    index = 0
    while index < da.length():
        if map.get(da[index]) is None:
            map.put(da[index], 1)
        else:
            map.put(da[index], map.get(da[index])+1)
        index += 1

    # Creates an array of all the pairs from the hashmap and then returns the mode(s) and the number of times they occurred
    keys_values = map.get_keys_and_values()
    mode = DynamicArray()
    times_occurred = 0
    index = 0
    while index < keys_values.length():
        if mode.length() == 0:
            mode.append(keys_values[index][0])
            times_occurred = keys_values[index][1]
        elif mode.length() != 0:
            if keys_values[index][1] == times_occurred:
                mode.append(keys_values[index][0])
            elif keys_values[index][1] > times_occurred:
                mode = DynamicArray()
                mode.append(keys_values[index][0])
                times_occurred = keys_values[index][1]
        index += 1
    return mode, times_occurred


# ------------------- BASIC TESTING ---------------------------------------- #


if __name__ == "__main__":

    print("\nPDF - put example 1")
    print("-------------------")
    m = HashMap(53, hash_function_1)
    for i in range(150):
        m.put('str' + str(i), i * 100)
        if i % 25 == 24:
            print(m.empty_buckets(), round(m.table_load(), 2), m.get_size(), m.get_capacity())

    print("\nPDF - put example 2")
    print("-------------------")
    m = HashMap(41, hash_function_2)
    for i in range(50):
        m.put('str' + str(i // 3), i * 100)
        if i % 10 == 9:
            print(m.empty_buckets(), round(m.table_load(), 2), m.get_size(), m.get_capacity())

    print("\nPDF - resize example 1")
    print("----------------------")
    m = HashMap(20, hash_function_1)
    m.put('key1', 10)
    print(m.get_size(), m.get_capacity(), m.get('key1'), m.contains_key('key1'))
    m.resize_table(30)
    print(m.get_size(), m.get_capacity(), m.get('key1'), m.contains_key('key1'))

    print("\nPDF - resize example 2")
    print("----------------------")
    m = HashMap(75, hash_function_2)
    keys = [i for i in range(1, 1000, 13)]
    for key in keys:
        m.put(str(key), key * 42)
    print(m.get_size(), m.get_capacity())

    for capacity in range(111, 1000, 117):
        m.resize_table(capacity)

        m.put('some key', 'some value')
        result = m.contains_key('some key')
        m.remove('some key')

        for key in keys:
            # all inserted keys must be present
            result &= m.contains_key(str(key))
            # NOT inserted keys must be absent
            result &= not m.contains_key(str(key + 1))
        print(capacity, result, m.get_size(), m.get_capacity(), round(m.table_load(), 2))

    print("\nPDF - table_load example 1")
    print("--------------------------")
    m = HashMap(101, hash_function_1)
    print(round(m.table_load(), 2))
    m.put('key1', 10)
    print(round(m.table_load(), 2))
    m.put('key2', 20)
    print(round(m.table_load(), 2))
    m.put('key1', 30)
    print(round(m.table_load(), 2))

    print("\nPDF - table_load example 2")
    print("--------------------------")
    m = HashMap(53, hash_function_1)
    for i in range(50):
        m.put('key' + str(i), i * 100)
        if i % 10 == 0:
            print(round(m.table_load(), 2), m.get_size(), m.get_capacity())

    print("\nPDF - empty_buckets example 1")
    print("-----------------------------")
    m = HashMap(101, hash_function_1)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())
    m.put('key1', 10)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())
    m.put('key2', 20)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())
    m.put('key1', 30)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())
    m.put('key4', 40)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())

    print("\nPDF - empty_buckets example 2")
    print("-----------------------------")
    m = HashMap(53, hash_function_1)
    for i in range(150):
        m.put('key' + str(i), i * 100)
        if i % 30 == 0:
            print(m.empty_buckets(), m.get_size(), m.get_capacity())

    print("\nPDF - get example 1")
    print("-------------------")
    m = HashMap(31, hash_function_1)
    print(m.get('key'))
    m.put('key1', 10)
    print(m.get('key1'))

    print("\nPDF - get example 2")
    print("-------------------")
    m = HashMap(151, hash_function_2)
    for i in range(200, 300, 7):
        m.put(str(i), i * 10)
    print(m.get_size(), m.get_capacity())
    for i in range(200, 300, 21):
        print(i, m.get(str(i)), m.get(str(i)) == i * 10)
        print(i + 1, m.get(str(i + 1)), m.get(str(i + 1)) == (i + 1) * 10)

    print("\nPDF - contains_key example 1")
    print("----------------------------")
    m = HashMap(53, hash_function_1)
    print(m.contains_key('key1'))
    m.put('key1', 10)
    m.put('key2', 20)
    m.put('key3', 30)
    print(m.contains_key('key1'))
    print(m.contains_key('key4'))
    print(m.contains_key('key2'))
    print(m.contains_key('key3'))
    m.remove('key3')
    print(m.contains_key('key3'))

    print("\nPDF - contains_key example 2")
    print("----------------------------")
    m = HashMap(79, hash_function_2)
    keys = [i for i in range(1, 1000, 20)]
    for key in keys:
        m.put(str(key), key * 42)
    print(m.get_size(), m.get_capacity())
    result = True
    for key in keys:
        # all inserted keys must be present
        result &= m.contains_key(str(key))
        # NOT inserted keys must be absent
        result &= not m.contains_key(str(key + 1))
    print(result)

    print("\nPDF - remove example 1")
    print("----------------------")
    m = HashMap(53, hash_function_1)
    print(m.get('key1'))
    m.put('key1', 10)
    print(m.get('key1'))
    m.remove('key1')
    print(m.get('key1'))
    m.remove('key4')

    print("\nPDF - get_keys_and_values example 1")
    print("------------------------")
    m = HashMap(11, hash_function_2)
    for i in range(1, 6):
        m.put(str(i), str(i * 10))
    print(m.get_keys_and_values())

    m.put('20', '200')
    m.remove('1')
    m.resize_table(2)
    print(m.get_keys_and_values())

    print("\nPDF - clear example 1")
    print("---------------------")
    m = HashMap(101, hash_function_1)
    print(m.get_size(), m.get_capacity())
    m.put('key1', 10)
    m.put('key2', 20)
    m.put('key1', 30)
    print(m.get_size(), m.get_capacity())
    m.clear()
    print(m.get_size(), m.get_capacity())

    print("\nPDF - clear example 2")
    print("---------------------")
    m = HashMap(53, hash_function_1)
    print(m.get_size(), m.get_capacity())
    m.put('key1', 10)
    print(m.get_size(), m.get_capacity())
    m.put('key2', 20)
    print(m.get_size(), m.get_capacity())
    m.resize_table(100)
    print(m.get_size(), m.get_capacity())
    m.clear()
    print(m.get_size(), m.get_capacity())

    print("\nPDF - find_mode example 1")
    print("-----------------------------")
    da = DynamicArray(["apple", "apple", "grape", "melon", "peach"])
    mode, frequency = find_mode(da)
    print(f"Input: {da}\nMode : {mode}, Frequency: {frequency}")

    print("\nPDF - find_mode example 2")
    print("-----------------------------")
    test_cases = (
        ["Arch", "Manjaro", "Manjaro", "Mint", "Mint", "Mint", "Ubuntu", "Ubuntu", "Ubuntu"],
        ["one", "two", "three", "four", "five"],
        ["2", "4", "2", "6", "8", "4", "1", "3", "4", "5", "7", "3", "3", "2"]
    )

    for case in test_cases:
        da = DynamicArray(case)
        mode, frequency = find_mode(da)
        print(f"Input: {da}\nMode : {mode}, Frequency: {frequency}\n")
