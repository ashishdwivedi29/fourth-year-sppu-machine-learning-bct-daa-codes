import heapq

# Node class to store data and frequency
class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    # for priority queue comparison
    def __lt__(self, other):
        return self.freq < other.freq


# Function to build Huffman Tree
def build_huffman_tree(char_freq):
    heap = []

    # Step 1: Push all characters and frequencies into heap
    for char, freq in char_freq.items():
        heapq.heappush(heap, Node(char, freq))

    # Step 2: Repeat until one node remains
    while len(heap) > 1:
        # Get two smallest frequency nodes
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        # Create new internal node with combined frequency
        new_node = Node(None, left.freq + right.freq)
        new_node.left = left
        new_node.right = right

        # Push new node back into heap
        heapq.heappush(heap, new_node)

    # Return the root of Huffman Tree
    return heap[0]


# Step 3: Generate Huffman Codes
def generate_codes(node, current_code, codes):
    if node is None:
        return

    # If leaf node, store code
    if node.char is not None:
        codes[node.char] = current_code
        return

    generate_codes(node.left, current_code + "0", codes)
    generate_codes(node.right, current_code + "1", codes)


# Step 4: Main program
def huffman_encoding(text):
    # Count frequency of each character
    freq = {}
    for char in text:
        freq[char] = freq.get(char, 0) + 1

    # Build Huffman Tree
    root = build_huffman_tree(freq)

    # Generate codes
    codes = {}
    generate_codes(root, "", codes)

    # Encode text
    encoded_text = "".join(codes[char] for char in text)

    print("Character codes:")
    for ch in codes:
        print(f"{ch}: {codes[ch]}")

    print("\nEncoded text:", encoded_text)


# Step 5: Take input from user
if __name__ == "__main__":
    text = input("Enter text to encode: ")
    huffman_encoding(text)

