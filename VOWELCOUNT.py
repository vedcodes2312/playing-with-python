"""  Write a Python program using a function to identify vowels in a given sentence.
   Your program should:

Store all vowels from the sentence in a list.

Count the frequency of each vowel using a dictionary (use the get() function).

Display both the list of vowels and their frequency.
Use if __name__ == "__main__": for the main program block.    """


# function to find vowels and their frequency

def vowel_details(sentence):
    vowels = "aeiouAEIOU"
    vowel_list=[]
    frequency = {}

    for ch in sentence:
        if ch in vowels:
            vowel_list.append(ch)
            frequency[ch]=frequency.get(ch,0) + 1
    return vowel_list,frequency

# main function

if __name__== "__main__":
    sentence = str(input("enter a sentence: "))
    vowel_list,frequency = vowel_details(sentence)

    if vowel_list:
       print("list of vowels",vowel_list)
       print("frequency of vowels:")
       for v,count in frequency.items() :
           print(f"{v} --> {count}")
    else:
        print("input sentence has no vowels")