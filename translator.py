import json
import re

def load_translations(file_path):
    """
    Loads the translation dictionary from a JSON file.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: The file {file_path} was not found.")
        return {}
    except json.JSONDecodeError:
        print(f"Error: The file {file_path} is not a valid JSON.")
        return {}

def translate_text(text, dictionary):
    """
    Translates English text to another language (Hindi) using the dictionary.
    Includes logic to translate whole phrases first, or split into individual words.
    """
    if not dictionary:
        return "Translation dictionary is empty."

    # Process text: strip whitespace and lower case to make input case-insensitive
    text = text.lower().strip()

    # Exact match for the entire phrase query first
    if text in dictionary:
        return dictionary[text]
    
    # Sort keys by length (descending). We do this so longer phrases
    # i.e. "how are you" get translated before simple single words "how" or "you"
    sorted_keys = sorted(dictionary.keys(), key=len, reverse=True)
    
    translated_text = text
    untranslated_words = False

    # Process sentences by iterating over the dictionary and translating matches
    for key in sorted_keys:
        # We use regex word boundaries '\b' to avoid partial replacements!
        # E.g. We only replace the exact word 'he' and avoid matching it inside 'hello'
        pattern = r'\b' + re.escape(key) + r'\b'
        
        # Substitute words if available
        translated_text = re.sub(pattern, dictionary[key], translated_text, flags=re.IGNORECASE)

    # Check if there are still normal English letters remaining in the output text
    # This denotes there are words that were not present in the dictionary.
    if re.search(r'[a-z]', translated_text):
        if translated_text == text:
            # If nothing was translated at all
            return "Translation not available"
        else:
            # If it partially translated the sentence
            untranslated_words = True
            
    if untranslated_words:
        # Join translated text and provide an informative context tip for beginners
        return translated_text + "\n(Note: Some words were not found in the dictionary)"
        
    return translated_text

# Example self-test block
if __name__ == "__main__":
    # Provides simple example usage of these functions internally
    test_dict = {"hello": "नमस्ते", "how are you": "आप कैसे हैं"}
    print(translate_text("Hello how are you", test_dict))
