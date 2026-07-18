
#!/usr/bin/env python3



def is_valid_username(username):

    if username == "":

        return False



    # The first character must be a letter

    if not username[0].isalpha():

        return False



    # The remaining characters can be letters, numbers, underscores, or dots

    for char in username:

        if not (char.isalnum() or char == "_" or char == "."):

            return False



    return True





def validate_user(username, minlen):

    if minlen < 1:

        raise ValueError("minlen must be at least 1")



    if len(username) < minlen:

        return False



    if not is_valid_username(username):

        return False



    return True





print(validate_user("blue.kale", 3))      # True

print(validate_user(".blue.kale", 3))     # False

print(validate_user("red_quinoa", 4))     # True

print(validate_user("_red_quinoa", 4))    # False
