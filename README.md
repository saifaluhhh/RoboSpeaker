# RoboSpeaker

RoboSpeaker is a Python-based Text-to-Speech (TTS) application that converts your typed text into spoken words. It uses the pyttsx3 library for offline speech synthesis and tkinter for the graphical user interface.

A simple Text-to-Speech (TTS) desktop application that allows users to make their computer speak any text aloud with adjustable voice (Male/Female) and speed control. It runs offline and is implemented with thread safety to avoid overlapping speech.

## Features
- Converts text into speech instantly.
- Option to choose between male or female voice.
- Adjustable speaking rate (speed).
- Thread-safe implementation using Python's threading module.
- Simple and lightweight GUI built with Tkinter.

## Technologies Used
- Python 3
- pyttsx3
- Tkinter
- Threading

## Installation
1. Clone the repository:
   git clone https://github.com/yourusername/RoboSpeaker.git
   cd RoboSpeaker

2. Install the required package:
   pip install pyttsx3

3. Run the program:
   python main.py

## Usage
1. Enter the text you want to convert to speech.
2. Select the desired voice (Male/Female).
3. Adjust the speaking rate if needed.
4. Click the "Speak" button to hear the output.

## Example
Input: Hello, welcome to RoboSpeaker!  
Output: The program will speak the same sentence using the selected voice.

## Author
Md Saifullah  
Developed using PyCharm, 2025.

## License
This project is open-source and available under the MIT License.
