import pygame
import time
class Code:
    def __init__(self):
        with open('alphabet_message.txt') as text:
            file = text.read().upper()
        self.message = file

        self.morse_code_message = ''
        self.morse_code = {"A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.", "G": "--.", "H": "....", "I": "..",
         "J": ".---", "K": "-.-", "L": ".-..", "M": "--",
         "N": "-.", "O": "---", "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-", "U": "..-", "V": "...-",
         "W": ".--", "X": "-..-", "Y": "-.--", "Z": "--..", "0": "-----", "1": ".----", "2": "..---", "3": "...--",
                           "4": "....-", "5": ".....", "6": "-....", "7": "--...", '8':"---..", "9": "----.",
                           ".": ".-.-.-", ",": "--..--", "?": "..--..", "'": ".----.", "!": "-.-.--", "/": "-..-.", "(": "-.--.", ")": "-.--.-", ":": "---...", ";": "-.-.-.", "=": "-...-",
                           "+": ".-.-.", "-": "-....-", "_": "..--.-", '"': ".-..-.", "$": "...-..-", "@": ".--.-."}


    def letter_to_morse_code(self):
        for i in self.message:
            if i in self.morse_code:
                self.morse_code_message += self.morse_code[i] + ' '
            elif i == ' ':
                self.morse_code_message += '  '
            else:
                self.morse_code_message += i

        return self.morse_code_message

    def morse_message(self):
        with open('morse_code_message.txt','w') as morse_file:
            morse_file.write(self.morse_code_message)
            morse_file.close()

    def morse_audio(self):
        for audio in self.morse_code_message:
            if audio == '.':
                pygame.init()
                pygame.mixer.music.load('e_sound_music.wav')
                pygame.mixer.music.play()
                time.sleep(0.5)
            elif audio == '-':
                pygame.init()
                pygame.mixer.music.load('t_sound_music.wav')
                pygame.mixer.music.play()
                time.sleep(0.2)
            elif audio == '  ':
                time.sleep(0.5)
            else:
                time.sleep(0.2)


