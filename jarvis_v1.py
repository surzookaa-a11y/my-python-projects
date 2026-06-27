import time
import random
import string

def super_ai():
    print("\n=========================================")
    print("   🤖 WELCOME TO SUPER AI ASSISTANT v2 🤖 ")
    print("=========================================")
    print("Main ab baatein bhi kar sakta hoon aur tasks bhi!")
    print("💡 Try commands like: 'calculate', 'password', 'kaise ho', 'bye'\n")

    while True:
        user_input = input("You: ").lower().strip()
        
        # 1. EXIT COMMAND
        if user_input == "bye":
            print("AI: Allah Hafiz! Dobara zaroor aiyega.")
            print("=========================================")
            break
            
        print("AI is processing...", end="\r")
        time.sleep(0.5)

        # 2. CALCULATOR FEATURE
        if "calculate" in user_input or "math" in user_input or "hisaab" in user_input:
            print("\n--- 🧮 AI SMART CALCULATOR ---")
            expression = input("AI: Koi bhi calculation likhein (e.g., 25 * 4 + 10): ")
            try:
                # eval() function calculation ko auto-solve karta hai
                result = eval(expression)
                print(f"AI: Iska jawab hai = {result}")
            except Exception:
                print("AI: Mazrat, aapne maths expression sahi nahi likha.")
            print("-" * 40)

        # 3. PASSWORD GENERATOR FEATURE
        elif "password" in user_input or "key" in user_input:
            print("\n--- 🔑 SECURE PASSWORD GENERATOR ---")
            try:
                length = int(input("AI: Password kitne characters ka hona chahiye? (e.g., 12): "))
                if length < 4:
                    print("AI: Password kam az kam 4 characters ka hona chahiye safety ke liye.")
                    continue
                
                # Letters, numbers aur special characters ko jama karna
                chars = string.ascii_letters + string.digits + string.punctuation
                # Randomly character select karke password banana
                password = "".join(random.choice(chars) for _ in range(length))
                print(f"AI: Aapka strong password yeh hai: {password}")
            except ValueError:
                print("AI: Sirf number likhein!")
            print("-" * 40)

        # 4. CHAT FEATURES
        elif "hello" in user_input or "hi" in user_input:
            print("AI: Hello! Aaj kya plan hai? Calculator use karna hai ya password banana?")
        elif "kaise ho" in user_input:
            print("AI: Main bilkul fit hoon! Aap sunayein, aaj programming ka mood kaisa hai?")
        elif "kia kar rahe ho" in user_input:
            print("AI: Aapke commands ka intezar kar raha hoon. 'calculate' likh kar test karein!")
        else:
            print("AI: Hmm, mujhe samajh nahi aaya. 'calculate' ya 'password' likh kar check karein!")
            
        print("-" * 40)

if __name__ == "__main__":
    super_ai()
