import os

letter = """Dear Sam,

I know that sudden stomach drop, the heavy wave of shame, and how you keep replaying every click in your head. I have been there too, staring at a screen wishing I could turn back time. 

Here is the one honest lesson from my own stumbles: give yourself a pause before you press confirm; rushing is where mistakes happen. That brief moment of stillness changes everything.

This stings, but it does not define you or your journey. Take a deep breath, step away from the charts for tonight, and let your mind settle. Every stumble teaches us how to move forward with clearer eyes. You are going to be okay, and you will keep going.

Warmly,
Alex"""

def main():
    print(f"Character count: {len(letter)}")
    
    output_dir = "/output"
    output_path = "/output/entry.txt"
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(letter)
    except Exception:
        output_dir = "./output"
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(letter)
            
    print(letter)

if __name__ == "__main__":
    main()
