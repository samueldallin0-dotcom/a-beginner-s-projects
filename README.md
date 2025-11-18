# Beginner's Projects – SHA-256 Password Cracker

A simple Python script that performs a SHA-256 dictionary attack.  
It reads words from a wordlist, hashes each one, and compares it to a target hash.  
If it matches, the password is displayed.

**Purpose:** Learning how basic password-cracking techniques work.  
**Note:** For educational use only. Do not use on systems without permission.

## Usage
1. Place your wordlist (e.g., `rockyou.txt`) in the project folder.  
2. Edit the `hash_target` variable with the hash you want to test.  
3. Run the script with Python 3.x:

```bash
python password_cracker.py
