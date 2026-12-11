text = 'the cat and the hat and the bat'
words = text.split(" ")          # splits on spaces into a list of words
counts = {}                   # empty dictionary: word -> how many times
i = 0
while i < len(words):
    word = words[i]
    counts[word] = counts.get(word, 0) + 1   # current count, or 0 if new
    i += 1
print(counts)