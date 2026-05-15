#wordle!
import random
from collections import Counter


'''
this is how one compares 2 unordered lists
x = ['a', 'b', 'a', 'b']
y = ['b', 'b', 'a', 'a']

print(Counter(x) == Counter(y))
'''


#picks a random word for the day
wordPool = ['earth', 'phone', 'glass', 'clock', 'feign', 'found', 'close']
todaysWord = list(random.choice(wordPool))

#player inputs their guess, which is split by characters into a list
playerGuess = list(input('what\'s your guess!'))

#check if characters of player match that of todayws word
if len(set(playerGuess) & set(todaysWord)) == 5:
    print('You are correct!')
elif len(set(playerGuess) & set(todaysWord)) == 4:
    print('✓✓✓✓✕')
elif len(set(playerGuess) & set(todaysWord)) == 3:
    print('✓✓✓✕✕')
elif len(set(playerGuess) & set(todaysWord)) == 2:
    print('✓✓✕✕✕')
elif len(set(playerGuess) & set(todaysWord)) == 1:
    print('✓✕✕✕✕')
else
    print('incorrect answer :(')



#goal is to detect correct and misplaced letters, first thing ill need some way to scan a list unordered, done
#next we need to count the matching elements of the two sets, which is done by;
'''
a = [1, 2, 3, 4, 5]
b = [9, 8, 7, 6, 5]
set(a) & set(b)
>>> {5}
'''