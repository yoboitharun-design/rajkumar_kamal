def naive_string_matching(text, pattern):
    n = len(text)
    m = len(pattern)
    positions = []
    for i in range(n - m + 1):
        j = 0
        while j < m and text[i + j] == pattern[j]:
            j += 1
        if j == m:
            positions.append(i)
    return positions

text = "ababcabcabababd"
pattern = "ababd"
positions = naive_string_matching(text, pattern)
print("Pattern found at positions:", positions)