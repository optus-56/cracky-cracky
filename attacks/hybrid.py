def hybrid_attack(hash_to_crack, wordlist, algo):
    with open(wordlist, "r") as wf:
        for word in wf:
            word = word.strip()
            for num in range(0, 10000):
                attempt = f"{word}{num}"
                if hash_password(attempt, algo) == hash_to_crack:
                    print(f"[+] Password found: {attempt}")
                    return attempt
