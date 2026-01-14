def is_polindrome(word):
    """
    used to check if word is a polindrome

    function gets 1 argument in form of string, if argument is spelled the same both from left and from right
    function returns true, 
    if not function returns false
    """
    reversed=word[::-1]   #stackoverflow goated
    if reversed==word:
        return True
    else:
        return False
    