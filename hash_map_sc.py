# Name: Aaron Ruse
# OSU Email: rusea@oregonstate.edu
# Course: CS261 - Data Structures
# Assignment: 06
# Due Date: 06-06-2024
# Description: Implement an optimized HashMap class that uses chaining for
# collision resolution inside the dynamic
# array.

from a6_include import (DynamicArray, LinkedList,
                        hash_function_1, hash_function_2)


class HashMap:
    def __init__(self, capacity: int = 11,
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
        Updates the key/value pair in the hash map. If the given key already
        exists in the hash map, its associated value must be replaced with
        the new value. If the given key is not in the hash map, a new
        key/value pair must be added.

        param key: A string used as the hashmap key.
        param value: The object associated with the key.
        """
        # Double the table size if the load value increases to 1 or above.
        if self.table_load() >= 1:
            self.resize_table(self._capacity * 2)

        # Create an index value using the hash function.
        index = self._hash_function(key) % self._capacity

        # A value already exists for that key, so replace it with the new
        # value.
        if self._buckets[index].contains(key) is not None:
            # self._buckets[index] is the SLL at that index, .contains()
            # searches for the key in the SLL, .value replaces the
            # current value for that key with the new value (this
            # is allowed because the variables of the SLNode are not private
            self._buckets[index].contains(key).value = value
        # No value exists for the key, so add the new key/value pair to the
        # hash map.
        else:
            self._buckets[index].insert(key, value)
            self._size += 1

    def resize_table(self, new_capacity: int) -> None:
        """
        Changes the capacity of the underlying table. If new_capacity < 1,
        this method does nothing. If new_capacity is not a prime number,
        the capacity will be updated to the next higher prime number

        param new_capacity: The int value used to update the capacity.
        """
        # Do not resize the hash table if the value is less than 1.
        if new_capacity < 1:
            return
        # Resize to the next larger prime size if original resize value is not
        # a prime value
        elif self._is_prime(new_capacity) is False:
            new_capacity = self._next_prime(new_capacity)

        # Fill a new array with the key, value pairs from the hash table. This
        # array will be parsed when rehashing the
        # indexes for new, larger table.
        new_array = DynamicArray()
        for heap_index in range(self._capacity):
            if self._buckets[heap_index].length() != 0:
                for node in self._buckets[heap_index]:
                    new_array.append(node)

        # Parse the array, rehash the index values and fill the larger hash
        # table with values from the array.
        self._capacity = new_capacity
        self.clear()
        for index in range(new_array.length()):
            array_node = new_array.get_at_index(index)
            self.put(array_node.key, array_node.value)

    def table_load(self) -> float:
        """
        Returns the current hash table load factor.

        return a float value the represents the load factor.
        """
        num_buckets = self._buckets.length()
        num_elements = self.get_size()
        return num_elements / num_buckets

    def empty_buckets(self) -> int:
        """
        Returns the number of empty buckets in the hash table.

        returns an int that represents the number of empty buckets.
        """
        empty_sum = 0
        # Parse the hash table and increase the empty_sum count when an empty
        # index is found.
        for index in range(self._capacity):
            if self._buckets[index].length() == 0:
                empty_sum += 1
        return empty_sum

    def get(self, key: str):
        """
        Returns the value associated with the given key. If the key is not in
        the hash map, the method returns None.

        param key: A string used as the hashmap key.

        return the object associated with the key.
        """
        # Create an index value using the hash function.
        index = self._hash_function(key) % self._capacity

        # Parse the SLL at the index looking for the key in a node. Return the
        # value if the key is found.
        for node in self._buckets[index]:
            if node.key == key:
                return node.value

    def contains_key(self, key: str) -> bool:
        """
        Returns True if the given key is in the hash map, otherwise it returns
        False.

        param key: A string used as the hashmap key.

        return a boolean value indicating if the key value pair is in the hash
        map
        """
        # Create an index value using the hash function.
        index = self._hash_function(key) % self._capacity

        # Parse SLL at the index looking for the key in a node.
        for node in self._buckets[index]:
            if node.key == key:
                return True
        return False

    def remove(self, key: str) -> None:
        """
        Removes the given key and its associated value from the hash map. If
        the key is not in the hash map, the method does nothing.

        param key: A string used as the hashmap key.
        """
        # Create an index value using the hash function.
        index = self._hash_function(key) % self._capacity

        # Parse the SLL at the index looking for the key in a node. Remove the
        # node if the key is found.
        for node in self._buckets[index]:
            if node.key == key:
                self._buckets[index].remove(key)
                self._size -= 1

    def get_keys_and_values(self) -> DynamicArray:
        """
        Returns a dynamic array where each index contains a tuple of a
        key/value pair stored in the hash map.

        return a DynamicArray containing all the key/value pairs.
        """
        new_array = DynamicArray()
        # Fill a new array with the key, value pairs from the hash table.
        for heap_index in range(self._capacity):
            if self._buckets[heap_index].length() != 0:
                for node in self._buckets[heap_index]:
                    new_array.append((node.key, node.value))
        return new_array

    def clear(self) -> None:
        """
        Clears the contents of the hash map. It does not change the underlying
        hash table capacity.
        """
        self._buckets = DynamicArray()
        # Set the hash table array to a new empty array.
        for _ in range(self._capacity):
            self._buckets.append(LinkedList())
        self._size = 0


def find_mode(da: DynamicArray) -> tuple[DynamicArray, int]:
    """
    Returns a tuple containing, in this order, a dynamic array comprising the
    mode (most occurring) value(s) of the given array, and an integer
    representing the highest frequency of occurrence for the mode value(s).

    param da: A tuple containing the mode and an integer representing the
    highest frequency of occurrence for the mode values
    """
    map = HashMap()
    # Create an array to hold the current mode values starting with the first
    # value in da.
    new_array = DynamicArray()
    new_array.append(da.get_at_index(0))
    current_mode = da.get_at_index(0)
    # Create a count to keep track of the current mode's frequency.
    current_mode_freq = 1

    # Parse da to add key, value pairs to the map hash table, where key is the
    # object in the da and value is the frequency of the object in da.
    for da_index in range(da.length()):
        da_element = da.get_at_index(da_index)
        # Add the da object to the map hash table if it does not already exist.
        if not map.contains_key(da_element):
            map.put(da_element, 1)
        # Increase the frequency value for the da object if it already exists
        # in the map hash table.
        else:
            map.put(da_element, map.get(da_element) + 1)

        if map.get(da_element) == current_mode_freq:
            # Add the da object to the mode array if it is not in there and
            # it's frequency = the current mode frequency.
            if da_element != current_mode:
                new_array.append(da_element)
        # if the da object has a higher frequency than the current mode, clear
        # the mode array and add the da object to it and update the current
        # mode frequency to the new node.
        elif map.get(da_element) > current_mode_freq:
            new_array = DynamicArray()
            new_array.append(da_element)
            current_mode_freq = map.get(da_element)
            current_mode = da_element

    return new_array, current_mode_freq


# ------------------- BASIC TESTING ---------------------------------------- #

if __name__ == "__main__":

    print("\nPDF - put example 1")
    print("-------------------")
    m = HashMap(53, hash_function_1)
    for i in range(150):
        m.put('str' + str(i), i * 100)
        if i % 25 == 24:
            print(m.empty_buckets(), round(m.table_load(), 2), m.get_size(),
                  m.get_capacity())

    print("\nPDF - put example 2")
    print("-------------------")
    m = HashMap(41, hash_function_2)
    for i in range(50):
        m.put('str' + str(i // 3), i * 100)
        if i % 10 == 9:
            print(m.empty_buckets(), round(m.table_load(), 2), m.get_size(),
                  m.get_capacity())

    print("\nPDF - resize example 1")
    print("----------------------")
    m = HashMap(20, hash_function_1)
    m.put('key1', 10)
    print(m.get_size(), m.get_capacity(), m.get('key1'),
          m.contains_key('key1'))
    m.resize_table(30)
    print(m.get_size(), m.get_capacity(), m.get('key1'),
          m.contains_key('key1'))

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
        print(capacity, result, m.get_size(), m.get_capacity(),
              round(m.table_load(), 2))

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
    #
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
    find_mode(da)
    mode, frequency = find_mode(da)
    print(f"Input: {da}\nMode : {mode}, Frequency: {frequency}")

    print("\nPDF - find_mode example 2")
    print("-----------------------------")
    test_cases = (
        ["Arch", "Manjaro", "Manjaro", "Mint", "Mint", "Mint", "Ubuntu",
         "Ubuntu", "Ubuntu"],
        ["one", "two", "three", "four", "five"],
        ["2", "4", "2", "6", "8", "4", "1", "3", "4", "5", "7", "3", "3", "2"]
    )

    for case in test_cases:
        da = DynamicArray(case)
        mode, frequency = find_mode(da)
        print(f"Input: {da}\nMode : {mode}, Frequency: {frequency}\n")
