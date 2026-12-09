# CH07 Lab Report: Trees and Huffman Coding

## Test Results

```text
Part 1: Directory traversal
BFS order:
root
docs
media
web
notes.txt
todo.txt
draft.docx
photo.png
song.mp3
index.html
style.css
DFS order:
root
docs
notes.txt
todo.txt
draft.docx
media
photo.png
song.mp3
web
index.html
style.css

Part 2: DFS vs BFS shortest path counterexample
DFS found target node:
<__main__.TreeNode object at 0x7f88167fc470>
BFS found target node:
<__main__.TreeNode object at 0x7f881660b590>

Part 3: Mini Huffman coding
Character frequencies:
{'h': 1, 'u': 3, 'f': 4, 'm': 2, 'a': 1, 'n': 3, ' ': 5, 'c': 2, 'o': 2, 'd': 2, 'i': 3, 'g': 1, 'b': 1, 'l': 1, 's': 3, 't': 1, 'r': 3, 'e': 5, 'q': 1}
Code table:
{'f': '000', 'c': '0010', 'l': '00110', 'b': '00111', ' ': '010', 'e': '011', 'u': '1000', 'r': '1001', 'n': '1010', 'i': '1011', 's': '1100', 'q': '11010', 'o': '11011', 'm': '11100', 'd': '11101', 'h': '111100', 'g': '111101', 'a': '111110', 't': '111111'}
Encoded bitstring:
11110010000000001110011111010100100010110111110110111010111101010001111000101100110111011100010111111100101101111000100001001110111110001000010010111101010000111010001010110111100
Decoded text:
huffman coding builds trees from frequencies
Round trip matches original:
True
Fixed-width bit count (8 times length of string):
352
Compressed bit count:
179
Round trip matches original:
True
Fixed-width bit count (8 times length of string):
352
Compressed bit count:
179
```

## Reflection Questions

1. **Explain the difference between BFS and DFS to someone who has never programmed.**

   BFS: You look at all the rooms on the ground floor first, then all the rooms on the second floor, level by level.

   DFS: You pick one door, go all the way down that hallway to the very last room, hit a dead end, and then walk all the way back to try another hallway.

   DFS technically finds keys but can miss the ones that were way closer. BFS checks everything close by first. It immediately spots the keys right next to you and grabs them. BFS always finds the closest paths.

2. **Why do frequent letters get shorter codes? Use your own code table.**

   Giving the most common letters shorter bit codes shrinks the total size of the message because those short codes get used over and over, while rare letters like Z take extra bits only once in a while.

3. **Your decoder reads a stream of bits with no separators and still gets it right. Why is there never any ambiguity?**

   Think of it like a special rule for secret door codes: no letter is allowed to be the starting piece of another letter's code. The moment your bits match a valid code, you know that letter is finished and can start reading the next one right away.
