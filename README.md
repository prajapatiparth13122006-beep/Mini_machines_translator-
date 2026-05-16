# Mini Machine Translation Demo

A beginner-friendly Python project that demonstrates the core fundamentals of how machine translation operates, completely built with built-in standard Python modules! It utilizes a dictionary-based translation mapping architecture to parse arrays of text phrases and simple sentences into full translations from English to Hindi.

## Features
- **Phrase and Word Levels**: Automatically substitutes full sentences exact matches seamlessly in addition to checking isolated words!
- **Case-Insensitive Input**: Correctly accepts combinations of capitals and lowercase combinations.
- **Fallbacks & Handlers**: Gives custom indicators when translations or specific vocab words fall beyond scope ("Translation not available").
- **Dynamic Extensibility**: All language sets sit simply inside a manageable external `translations.json` dataset for extreme customizability!
- **Bonus Feature (GUI)**: Explore translation interactively alongside standard shell usage thanks to an optional Tkinter GUI.

## Project Structure
```
mini_machine_translation/
├── translator.py          # Core translation logic functions processing phrase matches
├── translations.json      # Dataset database holding ~70 words and basic short phrases mapping 
├── main.py                # Core Python Command Line interface entry-point
├── gui.py                 # Optional Graphical User interface utilizing Tkinter natively
└── README.md              # Software reference 
```

## How to use the Project

### Prerequisites
- Python 3 is required. No external packages via `pip` are necessary! (Zero dependencies).

### Run the Command Line Tool
1. Open up the terminal / prompt!
2. `cd` into the project directory
   ```bash
   cd mini_machine_translation
   ```
3. Run `main.py`
   ```bash
   python main.py
   ```
4. Enter your English text. E.g. `hello how are you`.

### Run the GUI Application
Want a button interface?
1. Under the exact same directory, instead run `gui.py`!
   ```bash
   python gui.py
   ```
2. A window opens. Try testing "good morning friend" in the text block!

## Output Test Example
**Input**: 
`Enter English text: hello how are you`

**Output**: 
`Translated Text: नमस्ते आप कैसे हैं`
