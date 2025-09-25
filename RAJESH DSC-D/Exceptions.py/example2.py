try:
    num = int("abc")
    result = 10/0
except ValueError:
    print("invalid number")
except ZeroDivisionError:
    print("cannot divide by zero")
finally:
    print("Done")
