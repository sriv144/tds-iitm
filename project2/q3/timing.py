import subprocess
import time
import statistics

def measure(pin_guess, trials=30):
    durations = []
    for _ in range(trials):
        start = time.perf_counter()
        subprocess.run(['./pin_checker'], input=f'{pin_guess}\n', text=True, capture_output=True)
        durations.append(time.perf_counter() - start)
    return statistics.mean(durations)

if __name__ == '__main__':
    pin = ''
    for position in range(1, 9):
        best_digit = None
        best_time = -1
        for digit in '0123456789':
            candidate = ''.join([pin, digit, '0' * (8 - position)])
            avg = measure(candidate)
            print(f'pos={position} digit={digit} avg={avg:.6f}')
            if avg > best_time:
                best_time = avg
                best_digit = digit
        pin = f'{pin}{best_digit}'
        print(f'[+] Found digit {position}: {best_digit} (PIN so far: {pin})')
    print('Final PIN:', pin)
