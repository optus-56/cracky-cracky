from hashing import hash_password

def dictionary_attack(hash_value, wordlist_path):
	print(f"[+] Starting dictionary attack...")
	print(f"[+] Loading wordlist: {wordlist_path}")
	
	try: 
		with open(wordlist_path, "r", errors="ignore") as file:
			for word in file: 
				word = word.strip()
				
				if not word: 
					continue
				
				if hash_password(word) == hash_value:
					print(f"[✓] Match found! ")
					print(f"[+] Password: {word}")
					return word
					
		print(f"[-] Password not found in wordlist. ")
		return None
		
	except FileNotFoundError:
		print(f"[-] Error: Wordlist not found: {wordlist_path}")
		return None
