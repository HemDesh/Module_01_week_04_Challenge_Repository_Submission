
fz = 3
bz = 5
bn = 7
for n in range(1,100):
  fzcnt = 0
  bzcnt = 0
  bncnt = 0
  rmnder = 0
  chknum = n  
  result = ""
  while chknum % 3 == 0:
    chknum /= 3
    fzcnt += 1
    result += "Fizz"

  while chknum % 5 == 0:
    chknum /= 5
    bzcnt += 1
    result += "Buzz"

  while chknum % 7 == 0:

    chknum /= 7
    bncnt += 1
    result += "Bang"

  if result and chknum == 1:
    print (result)
  else:
    print (n)
