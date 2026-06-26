def frequentWords(text, k):
    words = text.split()
    freq = {}

    for word in words:
        freq[word] = freq.get(word, 0) + 1

    result = []
    for word in words:
        if freq[word] >= k and word not in result:
            result.append(word)
    return result

text = "a mouse is smaller than a dog but a dog is stronger"
k = 2
print(frequentWords(text,k))