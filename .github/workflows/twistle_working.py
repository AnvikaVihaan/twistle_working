import wx

app = wx.App(False)
frame = wx.Frame(None, title="TWISTLE", size=(800, 800))
panel = wx.Panel(frame)

panel.SetBackgroundColour("#008080")   


font = wx.Font(30, wx.FONTFAMILY_ROMAN, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL,)
output = wx.TextCtrl(panel, style=wx.TE_MULTILINE | wx.TE_READONLY | wx.TE_CENTER)
entry = wx.TextCtrl(panel)
output.SetFont(font)
button = wx.Button(panel, label="Submit")
output.SetBackgroundColour("#5FB7AE")



sizer = wx.BoxSizer(wx.VERTICAL)
sizer.Add(output, 1, wx.EXPAND | wx.ALL, 10)
sizer.Add(entry, 0, wx.EXPAND | wx.LEFT | wx.RIGHT, 10 )
sizer.Add(button, 0, wx.ALIGN_RIGHT | wx.ALL, 10)
panel.SetSizer(sizer)



user_input = None
waiting = False

def gui_print(*args):
    msg = " ".join(str(a) for a in args)
    output.AppendText(msg + "\n")

def on_submit(event):
    global user_input, waiting
    user_input = entry.GetValue()
    entry.SetValue("")
    waiting = False

def gui_input(prompt=""):
    global user_input, waiting
    gui_print(prompt)
    waiting = True
    while waiting:
        wx.GetApp().Yield()
    return user_input

button.Bind(wx.EVT_BUTTON, on_submit)

print = gui_print
input = gui_input

frame.Show()



#________________________________________________________________________________________________________________________

print("🧩TWISTLE🌪️\nRoll of dice decides the number of letters guessed per word each round.Correct guesses reveal letters that appear in the final answer, and the user wins if they collect all letters and deduce the correct word at the end.\n\n\n")
import random
def operation1(filename):
    with open(filename, "r") as file:
        word_list = [line.strip() for line in file if line.strip()]
    return word_list

def randomword(word_list):
    return random.choice(word_list)


word_list = operation1("word_file.txt")
answer= randomword(word_list).lower()


from nltk.corpus import words

words_dict = set(words.words())  

def check(string):
    return string.lower() in words_dict

def chance(g):
    res = ""
    for ch in g:
        if ch in finalans:
            res += f"[{ch}]"   
            letters.add(ch)
        else:
            res+=f"{ch}"
    print("Result:", res)

vowels = ["a", "e", "i", "o", "u"]
finalans = list(answer)
letters= set()
for i in range(1, 7):
    print(f"\nROUND {i}")
    
    dice = random.randint(3, 8)
    print(f"🎲 Guess a {dice} letter word. 🎲")
    guess = input("Enter guess: ").lower()
    if len(guess) == dice and check(guess)==True :
        chance(guess)
    else:
        print(f"Invalid input ❌")
        guess2= input("Guess again 💔:")
        chance(guess2)
print("Letters collected:", letters,"\n")

count=0
for i in answer:
    if i in letters:
        count+=1
if count==5:
    print("You have collected all the letters.🎊\n")
else:
    print(f"You have collected {count}/5 letters.😂🫵")

print("Guess the 5 letter word! 🔫")
a = input()
print("🔒 The answer you locked in 🤨: ",a)

t= a.lower()  
if t==answer:
    print("Correct answer!!✅😋🎉")
else:
    print("Wrong!❌🤡")
    print("Correct Answer:",answer)

#____________________________________________________________________________________________________________________________________________________________________________________________________________

app.MainLoop()
