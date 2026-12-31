full_dot = '●'
empty_dot = '○'

def create_character(char_name, strength, intelligence, charisma):
    if not isinstance(char_name, str):
        return "The character name should be a string"
    
    if char_name == "":
        return "The character should have a name"

    if len(char_name) > 10:
        return "The character name is too long"
    
    if ' ' in char_name:
        return "The character name should not contain spaces"

    if not all(isinstance(stat, int) for stat in (strength, intelligence, charisma)):
        return "All stats should be integers"

    if any(stat < 1 for stat in (strength, intelligence, charisma)):
        return "All stats should be no less than 1"

    if any(stat > 4 for stat in (strength, intelligence, charisma)):
        return "All stats should be no more than 4"

    if sum((strength, intelligence, charisma)) != 7:
        return "The character should start wih 7 points"

    return f'{char_name}\nSTR {strength * full_dot}{empty_dot * (10 - strength)}\nINT {intelligence * full_dot}{empty_dot * (10 - intelligence)}\nCHA {charisma * full_dot}{empty_dot * (10 -charisma)}'

print(create_character('ren', 4, 2, 1))