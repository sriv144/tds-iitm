import os
import time

def brute_force_pin():
    print("Starting timing attack on pin_checker...")
    pin = ""
    test_count = 10 # Runs each test 10 times to average out CPU noise
    
    # We need to find all 8 digits
    for position in range(8):
        max_time = 0
        best_digit = "0"
        
        # Test digits 0 through 9
        for digit in "0123456789":
            # Pad the rest of the PIN with zeros
            test_pin = pin + digit + "0" * (7 - position)
            total_time = 0
            
            for _ in range(test_count):
                start_time = time.time()
                # Run the binary and pass the test_pin
                os.system(f"echo '{test_pin}' | ./pin_checker > /dev/null")
                total_time += (time.time() - start_time)
                
            avg_time = total_time / test_count
            
            # The correct digit takes the longest to process
            if avg_time > max_time:
                max_time = avg_time
                best_digit = digit
                
        pin += best_digit
        print(f"Found digit {position + 1}: {best_digit} (Current PIN: {pin}{'*' * (7 - position)})")
        
    print(f"\nSuccess! The 8-digit PIN is: {pin}")

if __name__ == "__main__":
    brute_force_pin()
