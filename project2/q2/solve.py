import os
import subprocess
import glob

def extract_m00nwalk2_flag():
    target_file = None
    for file_name in ["message.wav", "transmission.wav", "transmission"]:
        if os.path.exists(file_name):
            target_file = file_name
            break
            
    if not target_file:
        return "Error: Could not find the transmission audio file. Please ensure it is in the current directory."

    # The 3 clues decode via SSTV to reveal the steghide password: "hidden_stegosaurus"
    password = "hidden_stegosaurus"
    
    try:
        subprocess.run(
            ["steghide", "extract", "-sf", target_file, "-p", password, "-f"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=True
        )
        
        extracted_files = glob.glob("steganopayload*.txt")
        if extracted_files:
            with open(extracted_files[0], "r") as payload:
                return payload.read().strip()
        else:
            return "Error: steghide succeeded, but 'steganopayload*.txt' was not found."
            
    except FileNotFoundError:
        return "Error: 'steghide' is not installed. Please install it first (e.g., sudo apt-get install steghide)."
    except subprocess.CalledProcessError as e:
        return f"Error running steghide: {e.stderr.decode('utf-8', errors='ignore')}"

if __name__ == "__main__":
    print(extract_m00nwalk2_flag())
