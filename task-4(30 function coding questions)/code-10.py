# 10. Check Vowel or Consonant
# - Create a function vowelorconsonant(ch).
# - Check whether the given alphabet is a vowel or consonant.

def vowelorconsonant(ch):
    ch=ch.lower()
    
    if ch in "aeiou":
        print("The given alphabet is a vowel")
    else:
        print("The given alphabet is a consonant")

vowelorconsonant("a")
vowelorconsonant("h")
vowelorconsonant("d")
vowelorconsonant("A")
