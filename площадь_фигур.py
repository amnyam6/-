import math

figure = input("Введите фигуру (треугольник / прямоугольник / круг): ").strip().lower()

if figure == "прямоугольник":
    a_str = input("Введите сторону a: ").strip()
    b_str = input("Введите сторону b: ").strip()

    try:
        a = float(a_str)
        b = float(b_str)
        if a <= 0 or b <= 0:
            print("Ошибка: значение должно быть положительным числом.")
        else:
            s = a * b
            print("Площадь прямоугольника со сторонами {} и {} равна {:.2f}".format(a, b, s))
    except ValueError:
        print("Ошибка: значение должно быть положительным числом.")

elif figure == "треугольник":
    way = input("Способ расчёта (1 — основание и высота, 2 — три стороны): ").strip()

    if way == "1":
        a_str = input("Введите основание a: ").strip()
        h_str = input("Введите высоту h: ").strip()
        try:
            a = float(a_str)
            h = float(h_str)
            if a <= 0 or h <= 0:
                print("Ошибка: значение должно быть положительным числом.")
            else:
                s = a * h / 2
                print("Площадь треугольника с основанием {} и высотой {} равна {:.2f}".format(a, h, s))
        except ValueError:
            print("Ошибка: значение должно быть положительным числом.")

    elif way == "2":
        sides_str = input("Введите стороны через пробел: ").strip()
        try:
            parts = sides_str.split()
            if len(parts) != 3:
                print("Ошибка: нужно ввести ровно три стороны.")
            else:
                a, b, c = map(float, parts)
                if a <= 0 or b <= 0 or c <= 0:
                    print("Ошибка: значение должно быть положительным числом.")
                elif a + b <= c or a + c <= b or b + c <= a:
                    print("Ошибка: треугольник с такими сторонами не существует.")
                else:
                    p = (a + b + c) / 2
                    s = math.sqrt(p * (p - a) * (p - b) * (p - c))
                    print("Площадь треугольника со сторонами {}, {}, {} равна {:.2f}".format(a, b, c, s))
        except ValueError:
            print("Ошибка: значение должно быть положительным числом.")
    else:
        print("Ошибка: неизвестный способ расчёта.")

elif figure == "круг":
    r_str = input("Введите радиус: ").strip()
    try:
        r = float(r_str)
        if r <= 0:
            print("Ошибка: значение должно быть положительным числом.")
        else:
            s = math.pi * r ** 2
            print("Площадь круга с радиусом {} равна {:.2f}".format(r, s))
    except ValueError:
        print("Ошибка: значение должно быть положительным числом.")

else:
    print("Ошибка: неизвестная фигура.")
