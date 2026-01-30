s = "banana"
done = []

for i in range(len(s)):
    if s[i] not in done:   # equivalent to the C membership check
        count = 0
        for j in range(len(s)):
            if s[i] == s[j]:
                count += 1
        print(s[i], "=", count)
        done.append(s[i])  # mark as processed
