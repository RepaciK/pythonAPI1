import requests

def get_definition(word): #endpoint for picked word
    url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()  #converts response to py object (list/dict)

      
        entry = data[0]   #first result

        print(f"Word: {entry['word']}")

        if "phonetic" in entry:  #prints phonetic if it's there
            print(f"Phonetic: {entry['phonetic']}")

        for meaning in entry["meanings"]:
            part_of_speech = meaning["partOfSpeech"]
            print(f"\nPart of speech: {part_of_speech}")

            for d in meaning["definitions"]:  
                print(f" - Definition: {d['definition']}")
                if "example" in d:
                    print(f"   Example: {d['example']}")

    else:
        print(f"Error: {response.status_code} (couldn’t fetch definition)")

get_definition("hello")
