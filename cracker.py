import argparse
from attacks.dictionary import dictionary_attack
from attacks.bruteforce import brute_force_attack
from attacks.hybrid import hybrid_attack

FULL_CHARSET = (
    "abcdefghijklmnopqrstuvwxyz"
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    "0123456789"
)

def main():
    parser = argparse.ArgumentParser(description="Password Cracker")
    
    parser.add_argument(
        "-H", "--hash",
        required=True,
        help="Target MD5 hash to crack"
    )
    
    parser.add_argument(
        "-w", "--wordlist",
        help="Wordlist file for dictionary attack"
    )
    
    parser.add_argument(
        "-a", "--attack",
        required=True,
        choices=["dictionary", "bruteforce", "hybrid"],
        help="Choose attack type"
    )

    parser.add_argument(
        "-l", "--length",
        type=int,
        default=5,
        help="Maximum password length"
    )

    parser.add_argument(
        "-p", "--processes",
        type=int,
        default=None,
        help="Number of processes for brute-force attacks"
    )
    
    args = parser.parse_args()
    
    print(f"[+] Selected attack: {args.attack}")
    
    if args.attack == "dictionary":
        if not args.wordlist: 
            print("[-] Wordlist required for dictionary attack. Use -w <file>")
            return
        dictionary_attack(args.hash, args.wordlist)
    
    elif args.attack == "bruteforce":
        print(f"[+] Starting brute-force attack ...")
        result = brute_force_attack(
            hash_to_crack=args.hash,
            charset=FULL_CHARSET,
            max_length=args.length,
            workers=args.processes
        )
        
        if result: 
            print(f"[+] Password found: {result}")
        else:
            print("[-] Password not found.")

    elif args.attack == "hybrid":
        if not args.wordlist:
            print("[-] Wordlist required for hybrid attack. Use -w <file>")
            return
        hybrid_attack(args.hash, args.wordlist)
        
    else:
        print("[-] Unknown attack mode.")
        
if __name__ == "__main__":
    main()
