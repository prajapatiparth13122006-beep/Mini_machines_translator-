import os
from translator import load_translations, translate_text

# Use an absolute path to easily run this tool from any directory safely
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "translations.json")

def main():
    print("="*45)
    print("    Welcome to Mini Machine Translation!")
    print("             (English -> Hindi)       ")
    print("="*45)

    # 1. Load the translation dictionary
    dictionary = load_translations(DATA_FILE)
    
    if not dictionary:
        print("Could not load translation data. Exiting...")
        return

    print(f"Loaded {len(dictionary)} words/phrases successfully.")
    print("Type 'exit' or 'quit' to stop the program.\n")

    # Start a loop to continuously accept inputs
    while True:
        try:
            # 2. Accept input from user
            user_input = input("Enter English text: ").strip()
            
            # Allow users to break out of the program easily
            if user_input.lower() in ['exit', 'quit']:
                print("Thank you for using the Mini Translator. Goodbye!")
                break
            
            # Prevent processing of empty lines
            if not user_input:
                continue

            # 3. Process text and translate words if available
            translated = translate_text(user_input, dictionary)
            
            # 4. Output Example result
            print(f"Translated Text: {translated}\n")
            
        # Elegantly handle users typing Ctrl+C
        except KeyboardInterrupt:
            print("\nExiting program...")
            break

if __name__ == "__main__":
    # Program entry point execution begins here
    main()
