# Name: Sam Mock
# OSU Email: Mocks@oregonstate.edu
# Course: CS261 - Data Structures
# Assignment: 6
# Due Date: 6/5/2025
# Description: Hashmaps

from a6_include import (DynamicArray, DynamicArrayException, HashEntry,
                        hash_function_1, hash_function_2)


class HashMap:
    def __init__(self, capacity: int, function) -> None:
        """
        Initialize new HashMap that uses
        quadratic probing for collision resolution
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        self._buckets = DynamicArray()

        # capacity must be a prime number
        self._capacity = self._next_prime(capacity)
        for _ in range(self._capacity):
            self._buckets.append(None)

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
        Increment from given number to find the closest prime number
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
        Puts the key and value into the hashmap, calling the resize if necessary

        :param key: The key of the pair
        :param value: The value of the pair
        """

        # Calls resize if load is too high
        if self.table_load()>=0.5:
            self.resize_table(self._capacity*2)

        # Uses quad probing to locate a valid location for the hash entry, then places it
        hash_val = self._hash_function(key)
        placed = False
        quad_probe = 0
        while placed is False:
            location = (hash_val + quad_probe ** 2) % self._capacity
            if self._buckets[location] is None or self._buckets[location].is_tombstone is True:
                self._buckets[location] = HashEntry(key, value)
                placed = True
                self._size += 1
            elif self._buckets[location].key == key:
                self._buckets[location].value = value
                placed = True
            else:
                quad_probe += 1

    def resize_table(self, new_capacity: int) -> None:
        """
        Resizes array of the hashmap

        :param new_capacity: The capacity the array will be resized to
        """

        old_map = self._buckets
        old_capacity = self._capacity
        # Makes sure the new capacity is larger thant he number of elements
        if new_capacity < self._size:
            return

        # Makes sure the new capacity is a prime and then makes the new array at the new capacity
        if self._is_prime(new_capacity) is False:
            new_capacity = self._next_prime(new_capacity)
        new_map = DynamicArray()
        index = 0
        while index < new_capacity:
            new_map.append(None)
            index += 1

        # Places the new array and capacity into the hashmap and hashes all the values back into it
        self._buckets = new_map
        self._capacity = new_capacity
        self._size = 0
        index = 0
        while index < old_capacity:
            if old_map[index] is not None and old_map[index].is_tombstone is False:
                self.put(old_map[index].key, old_map[index].value)
            index += 1

    def table_load(self) -> float:
        """
        Checks the table load

        :return float: The table load
        """

        # Calculates and returns the table load factor
        return self._size/self._capacity

    def empty_buckets(self) -> int:
        """
        Counts the number of empty buckets

        :return int: The number of empty buckets in the array
        """

        index = 0
        empty_buckets = 0
        # Calculates the number of empty buckets
        while index < self._capacity:
            if self._buckets[index] is None or self._buckets[index].is_tombstone is True:
                empty_buckets += 1
                index += 1
            else:
                index += 1
        return empty_buckets

    def get(self, key: str) -> object:
        """
        Gets the value of a certain key from the hashmap

        :param key: The key to be located

        :return object: The value paired with the located key
        """

        hash_val = self._hash_function(key)
        quad_probe = 0
        location = (hash_val + quad_probe ** 2) % self._capacity
        # Locates the key inside the array and returns its paired value
        while self._buckets[location] is not None:
            if self._buckets[location] is not None:
                if self._buckets[location].key == key and self._buckets[location].is_tombstone is False:
                    return self._buckets[location].value
                else:
                    quad_probe += 1
                    location = (hash_val + quad_probe ** 2) % self._capacity

    def contains_key(self, key: str) -> bool:
        """
        Checks to see if the hashmap contains a certain key

        :param key: The key being searched for

        :return bool: True if it's found, false if not
        """

        hash_val = self._hash_function(key)
        quad_probe = 0
        location = (hash_val + quad_probe ** 2) % self._capacity
        # Looks for the key and if found returns True, False if not
        while self._buckets[location] is not None:
            if self._buckets[location] is not None:
                if self._buckets[location].key == key and self._buckets[location].is_tombstone is False:
                    return True
                else:
                    quad_probe += 1
                    location = (hash_val + quad_probe ** 2) % self._capacity
        return False

    def remove(self, key: str) -> None:
        """
        Removes an entry from the hashmap by setting the tombstone value to True

        :param key: The key of the pair to be removed
        """

        hash_val = self._hash_function(key)
        quad_probe = 0
        location = (hash_val + quad_probe ** 2) % self._capacity
        # Searches for the key and if found, removes it if found by changing the tombstone value to True
        while self._buckets[location] is not None:
            if self._buckets[location].key == key and self._buckets[location].is_tombstone is False:
                self._buckets[location].is_tombstone = True
                self._size -= 1
                return
            else:
                quad_probe += 1
                location = (hash_val + quad_probe ** 2) % self._capacity

    def get_keys_and_values(self) -> DynamicArray:
        """
        Finds and returns all the active pairs in the hashmap

        :return DynamicArray: Returns a dynamic array with all the pairs in the hashmap that are not tombstones
        """

        key_and_values = DynamicArray()
        index = 0
        # Iterates over the array in the hashmap and writes all the active pairs to an array
        while index < self._capacity:
            if self._buckets[index] is not None and self._buckets[index].is_tombstone is False:
                key_and_values.append((self._buckets[index].key, self._buckets[index].value))
            index += 1
        return key_and_values

    def clear(self) -> None:
        """
        Clears the hashmap
        """

        # Goes over the entire array of the hashmap and sets all indexes to None
        index = 0
        while index < self._capacity:
            self._buckets[index] = None
            index += 1
        self._size = 0

    def __iter__(self):
        """
        Creates an iterator for the hashmap
        """

        # Creates interator by setting index to 0 and returning self
        self._index = 0
        return self

    def __next__(self):
        """
        Iterates over the hashmap
        """

        # Raises an exception if index goes out of bounds
        try:
            value = self._buckets[self._index]
        except DynamicArrayException:
            raise StopIteration


        # Iterates by increasing the index by 1 and returning the value
        while self._index < self._capacity:
            value = self._buckets[self._index]
            self._index += 1
            if value is not None and value.is_tombstone is False:
                return value
        raise StopIteration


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
    keys = [i for i in range(25, 1000, 13)]
    for key in keys:
        m.put(str(key), key * 42)
    print(m.get_size(), m.get_capacity())

    for capacity in range(111, 1000, 117):
        m.resize_table(capacity)

        if m.table_load() > 0.5:
            print(f"Check that the load factor is acceptable after the call to resize_table().\n"
                  f"Your load factor is {round(m.table_load(), 2)} and should be less than or equal to 0.5")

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
    m = HashMap(11, hash_function_1)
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

    m.resize_table(2)
    print(m.get_keys_and_values())

    m.put('20', '200')
    m.remove('1')
    m.resize_table(12)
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

    print("\nPDF - __iter__(), __next__() example 1")
    print("---------------------")
    m = HashMap(10, hash_function_1)
    for i in range(5):
        m.put(str(i), str(i * 10))
    print(m)
    for item in m:
        print('K:', item.key, 'V:', item.value)

    print("\nPDF - __iter__(), __next__() example 2")
    print("---------------------")
    m = HashMap(10, hash_function_2)
    for i in range(5):
        m.put(str(i), str(i * 24))
    m.remove('0')
    m.remove('4')
    print(m)
    for item in m:
        print('K:', item.key, 'V:', item.value)
