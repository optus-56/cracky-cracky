import itertools
import multiprocessing
import time
from hashing import hash_password

def worker(hash_to_crack, charset, lengths, found_flag, result, counter):
    for length in lengths:
        if found_flag.value:
            return

        total_combos = len(charset) ** length

        for combo in itertools.product(charset, repeat=length):
            if found_flag.value:
                return

            attempt = "".join(combo)

            with counter.get_lock():
                counter.value += 1

            if hash_password(attempt) == hash_to_crack:
                result.value = attempt.encode()
                found_flag.value = True
                return

def chunk_lengths(max_length, workers):
    lengths = list(range(1, max_length + 1))
    return [lengths[i::workers] for i in range(workers)]

def monitor(total_combinations, counter, found_flag):
    last_count = 0
    t0 = time.time()

    while not found_flag.value:
        time.sleep(1)

        now = counter.value
        elapsed = time.time() - t0
        speed = now - last_count
        last_count = now

        percent = (now / total_combinations * 100)
        bar_length = 30
        filled = int(percent / (100/ bar_length))
        bar = "█" * filled + "-" * (bar_length - filled)
        
        print(f"\r{bar}] {percent: .2f}% | {speed}/s", end = "")

        if percent >= 100:
            break

    print()

def total_space():
    return sum(len(charset) ** i for i in range(1, max_length+1))

def brute_force_attack(hash_to_crack, charset, max_length=5, workers=None):
    if workers is None: 
        workers = multiprocessing.cpu_count()

    manager = multiprocessing.Manager()
    found_flag = multiprocessing.Value('b', False)
    result = manager.Value('bytes', b"")

    counter = multiprocessing.Value('i', 0)

    length_groups = chunk_lengths(max_length, workers)

    total_combinations = sum(len(charset) ** i for i in range(1, max_length+1))

    monitor_process = multiprocessing.Process(
        target=monitor,
        args = (total_combinations, counter, found_flag)
    )
    monitor_process.start()

    processes = []

    for group in length_groups:
        p = multiprocessing.Process(
            target=worker,
            args=(hash_to_crack, charset, group, found_flag, result, counter)
        )
        processes.append(p)
        p.start()

    for p in processes:
        p.join()
    
    found_flag.value = True
    monitor_process.join()

    if result.value: 
        return result.value.decode()
    return None
