import random
stages = [r'''
  +---+

  |   |
  O   |
 /|\  |
 / \  |

      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |

      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |

      |
      |
=========
''', r'''
  +---+

  |   |
  O   |
 /|   |

      |
      |
=========
''', r'''
  +---+

  |   |
  O   |

  |   |
      |

      |
=========
''', r'''
  +---+
  |   |
  O   |

      |
      |
      |
=========
''', r'''
  +---+

  |   |
      |

      |
      |
      |
=========
''']

word_list=["aardvark","baboon","camel"]
lives=6
chosen_word=random.choice(word_list)
print(chosen_word)
placeholder=""
for words in chosen_word:
    words="_"
    placeholder+=words
print(placeholder)
game_over=False
correct_letter=[]
while not game_over:
    print(f"{lives}/6")
    guess=input("pick a letter: ").lower()
    if guess in correct_letter:
        print("you've already guessed",(guess))
    display=""
    for letter in chosen_word:
        if letter==guess:
            display+=letter
            correct_letter.append(letter)
        elif letter in correct_letter:
            display+=letter
        else:
            display+="_"                  
    print("word to guess: ",display)
    if guess not in chosen_word:
        lives-=1
        print("you guessed",guess,"thats not in the word. you lose a life")
        if lives==0:
            print("you lose.the word was: ",chosen_word)
            game_over=True
    print(stages[lives])
