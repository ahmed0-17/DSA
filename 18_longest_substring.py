def length_of_longest_substring(s: str) -> int:
    last_seen: dict[str, int] = {}
    left = 0
    max_len = 0

    for right, ch in enumerate(s):
        # Agar ch pehle aa chuka hai aur current window ke andar hai,
        # toh left ko jump kara kar duplicate se aage le aao.
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1

        last_seen[ch] = right
        max_len = max(max_len, right - left + 1)

    return max_len