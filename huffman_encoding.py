import heapq  # for priority queue (smallest element first)

def huffman_encoding(char_freq):
    heap = [[freq, [char, ""]] for char, freq in char_freq.items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        low1 = heapq.heappop(heap)
        low2 = heapq.heappop(heap)
        for pair in low1[1:]:
            pair[1] = "0" + pair[1]
        for pair in low2[1:]:
            pair[1] = "1" + pair[1]
        heapq.heappush(heap, [low1[0] + low2[0]] + low1[1:] + low2[1:])

    return sorted(heapq.heappop(heap)[1:], key=lambda p: (len(p[-1]), p))

char_freq = {'a': 5, 'b': 9, 'c': 12, 'd': 13, 'e': 16, 'f': 45}

huffman_codes = huffman_encoding(char_freq)

print("Character Huffman Codes:")
for char, code in huffman_codes:
    print(f"{char}: {code}")
