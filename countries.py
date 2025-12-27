Countries_languages = {
    "France": "French",
    "Japan": "Japanese",
    "Spain": "Spanish",
    "United States": "English",
    "Russia": "Russian",
    "India": "Hindi",
    "Canada": "French",
    "China": "Mandarin",
    "Saudi Arabia": "Arabic",
    "Turkey": "Turkish"
}
print(Countries_languages) #this prints the original dictionary above

Countries_languages["Germany"] = "German" #this adds Germany and German to the dictionary
print(Countries_languages)

del Countries_languages["Germany"] #this removes Germany and German to the dictionary
print(Countries_languages)

Countries_languages["China"] = "Putonghua" #this changes the value for China from Mandarin to Putonghua
print(Countries_languages)

old_key = "Spain"
new_key = "Mexico"

if old_key in Countries_languages: #this changes the key from Spain to Mexico
    value = Countries_languages.pop(old_key)
    Countries_languages[new_key] = value
    print(Countries_languages)

for key in Countries_languages: #this iterates through the keys
        print(key)

for value in Countries_languages.values(): #this iterates through the values
        print(value)

for key, value in Countries_languages.items(): #this iterates through both the keys and values
    print(key, value)