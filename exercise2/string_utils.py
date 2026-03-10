


def reverse_string(s: str) -> str:
    n=len(s)
    S=""
    for i in range(n-1,-1,-1):
        S+=s[i]
    return S    
        

def count_vowels(s: str) -> int:
    L=["a","e","o","u","i"]
    c=0
    for e in s:
        if e in L: c+=1
    return c    

def is_palindrome(s: str) -> bool:
    n = len(s)

    for i in range(n // 2):
        if s[i] != s[n - 1 - i]:
            return False

    return True


def capitalize_words(s: str) -> str:
    words = s.split()
    result = []

    for word in words:
        result.append(word.capitalize())

    return " ".join(result)
print(reverse_string("art"))
print(count_vowels("yassine"))
print(capitalize_words(' hello yassine'))