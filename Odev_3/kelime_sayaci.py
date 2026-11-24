  
# kelime sayısı, toplam karkter sayısı, en uzun kelimenin uzunluğu,her bir kelimenn kç kez tekrar ettiği.

text = input("Enter a text: ")

words = text.lower().split()

word_count = len(words) #kelime sayısı

char_count = len(text) #toplam karakter sayısı

if words:
    longest = max(len(w) for w in words)
else:
    longest = 0 #en uzun kelimenin uzunlugu

frequency = {}
for w in words:
    if w in frequency:
        frequency[w] += 1
    else:
        frequency[w] = 1 #her kelimenin kaç kez tekrar ettiği

print(f"Word count:{word_count}")
print(f"Total character count: {char_count}")
print(f"Length of the longest word: {longest}")
print("Word frequencies:")
for word, count in frequency.items():
    print(f"  {word}: {count}")

