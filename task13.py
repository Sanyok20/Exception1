try:
    price = int(input("Введіть вихідну ціну товару : "))
    discount = float(input("Введіть відсоток знижки : "))
    discount_price = price * (discount / 100)
    final_price = price - discount_price
    print(f"Фінальна ціна товару = {round(final_price)}")
except ValueError:
    print("Помилка перетворення")
finally:
    print("Обчислення завершено")
# -------------------------------------------------------
try:
    sum_in_dollars = int(input("Введіть суму в доларах : "))
    exchange_rate = float(input("Введіть курс обміну на євро : "))
    if exchange_rate == 0:
        raise Exception("Курс обміну не може дорівнювати нулю")
    sum_in_euros = sum_in_dollars * exchange_rate
    print(f"Сума в євро = {sum_in_euros}")
except ValueError:
    print("Некоректне введення")
except Exception as ex:
    print(ex)
finally:
    print("Операцію завершено")
# ----------------------------------------------------------------
try:
    marks = list(map(int, input("Введіть оцінки студентів через пробіл : ").split()))
    average_of_marks = sum(marks) / len(marks)
    print(round(average_of_marks))
except ValueError:
    print("Не вдається перетворити значення")
except ZeroDivisionError:
    print("Список оцінок порожній")
finally:
    print("Завершення обчислень")
# -----------------------------------------------------------------------------------
try:
    sum_for_withdraw = int(input("Введіть суму для зняття : "))
    if sum_for_withdraw % 10 == 0 and sum_for_withdraw <= 1000:
        print(sum_for_withdraw)
    else:
        raise Exception("Некоректна сума для зняття")
except ValueError:
    print("Некоректне введення")
except Exception as ex:
    print(ex)
finally:
    print("Транзакція завершена")
# -------------------------------------------------------------
try:
    order_number = input("Введіть номер замовлення : ")
    if order_number.startswith("ORD") and order_number[3:].isdigit():
        print(order_number)
    else:
        raise Exception("Неправильний формат номера замовлення")
except Exception as ex:
    print(ex)
finally:
    print("Перевірку завершено")
# --------------------------------------------------------------
try:
    sequence_of_numbers = input("Введіть послідовність чисел через пробіл : ").split()
    checked_numbers = []
    for number in sequence_of_numbers:
        try:
            checked_numbers.append(int(number))
        except ValueError:
            print("Попередження некоректне значення")
    sum_of_numbers = sum(checked_numbers)
    average_of_numbers = sum_of_numbers / len(checked_numbers) 
    print(sum_of_numbers)
    print(round(average_of_numbers))
except ZeroDivisionError:
    print("Порожній список")
finally:
    print("Обробку даних завершено")
# -----------------------------------------------------------------------------------------
