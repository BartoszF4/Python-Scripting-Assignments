import time
start = time.time()

PESEL_LENGTH = 11
PESEL_WEIGHT = (1, 3, 7, 9, 1, 3, 7, 9, 1, 3)


# check length correctness
def length_correctness(a):
    return len(a) == PESEL_LENGTH


# check invalid digits
def digit_correctness(a):
    return a.isdigit()


# check leap year
def leap_year(a):
    if a % 4 != 0:
        return False
    elif a % 100 != 0:
        return True
    elif a % 400 == 0:
        return True
    return False


# check date correctness
def date_correctness(a):
    month = int(a[2:4])
    year = int(a[0:2])
    day = int(a[4:6])


# correct year
    if month > 0 and month < 13:
        year += 1900
    elif month > 20 and month < 33:
        year += 2000
    elif month > 40 and month < 53:
        year += 2100
    elif month > 60 and month < 73:
        year += 2200
    elif month > 80 and month < 93:
        year += 1800
    month = month % 20

    if month == 0 or month >= 13:
        return False

    else:
        if month in [1, 3, 5, 7, 8, 10, 12]:
            if day <= 31 and day > 0:
                return True
            else:
                return False
        elif month in [4, 6, 9, 11]:
            if day <= 30 and day > 0:
                return True
            else:
                return False
        else:
            if leap_year(year):
                if day <= 29 and day > 0:
                    return True
                else:
                    return False
            else:
                if day <= 28 and day > 0:
                    return True
                else:
                    return False


# check sum correctness
def sum_correctness(a):
    sum1 = 0
    for i in range(0, 10):
        sum1 += int(a[i]) * PESEL_WEIGHT[i]
    checksum = (10 - (sum1 % 10)) % 10
    return checksum == int(a[-1])


# check sex
def is_male(a):
    return int(a[9]) % 2 != 0


# counters
total = correct = male = female = 0
invalid_length = invalid_digit = invalid_date = invalid_checksum = 0
file = open("1e6eval.txt", 'r')
# main processing loop
for pesel in file:
    Pesel = pesel.strip()
    total += 1

    if not length_correctness(Pesel):
        invalid_length += 1
        continue

    elif not digit_correctness(Pesel):
        invalid_digit += 1
        continue

    elif not date_correctness(Pesel):
        invalid_date += 1
        continue

    elif not sum_correctness(Pesel):
        invalid_checksum += 1
        continue

    else:
        correct += 1
        if is_male(Pesel):
            male += 1
        else:
            female += 1


file.close()
# show results
print(total, correct, female, male)
print(invalid_length, invalid_digit, invalid_date, invalid_checksum)
print("Runtime [s]= ", time.time()-start)
