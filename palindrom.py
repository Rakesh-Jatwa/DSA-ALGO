


def palindromeNumber(number):
  n = number
  result = 0
  while number > 0:
    lastNumber = number % 10
    result = (result * 10) + lastNumber
    number = number//10

  if n == result:
    print("number is palindrom")
  else:
    print ("NOt is palindrom")



palindromeNumber(1234)