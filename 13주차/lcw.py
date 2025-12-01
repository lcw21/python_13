#과제39
def print_numbers(n):
  for i in range(n+1):
    if i % 2 != 0:
      print(i)
num = int(input('숫자입력: '))
print_numbers(num)

#과제40
def print_numbers(n):
  if n % 3 == 0:
    print(n)
  else:
    print("출력할 수 없습니다.")
num = int(input("숫자 입력: "))
print_numbers(num)

#과제41
def print_numbers(a,b,c,d):
  numbers = [a,b,c,d]
  max_val = max(numbers)
  min_val = min(numbers)
  return max_val, min_val

n1,n2,n3,n4 = map(int,input("숫자 4개 입력: ").split())
print_numbers(n1,n2,n3,n4)

#과제42
def print_numbers(n):
  for i in range(n+1):
    if i % 2 != 0:
      print(i)
num = int(input('숫자입력: '))
print_numbers(num)

#과제43
def fac_num(n):
  result = 1
  for i in range(1, n+1):
    result*=i
  return result
num = int(input("0보다 크거나 같은 정수 입력: "))
if num < 0:
  print("잘못된 입력입니다.")
else:
  print(fac_num(num))
  
#과제44
def ab(n1,n2):
  total= 0
  for i in range(n1,n2+1):
    for j in range(1,10):
      result = i * j
      if result >= 30:
        total +=  result
  return total
i, j = map(int,input("2이상 9이하의 숫자 2개 입력: ").split())
ab(i, j)

#과제45
def sum_list(ipli):
  total = 0
  for num in ipli:
    total += num
  print(total)

a = [1,2,3,4,5]
sum_list(a)