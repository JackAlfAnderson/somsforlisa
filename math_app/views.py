from django.shortcuts import render

# Главная страница
def home(request):
    return render(request, 'math_app/home.html')

# Калькулятор
def calculator(request):
    result = None  # пока нет результата
    
    # Если пользователь нажал кнопку "Вычислить"
    if request.method == 'POST':
        num1 = float(request.POST['num1'])  # берём число 1 из формы
        num2 = float(request.POST['num2'])  # берём число 2 из формы
        operation = request.POST['operation']  # берём операцию
        
        if operation == 'add':
            result = num1 + num2
        elif operation == 'sub':
            result = num1 - num2
        elif operation == 'mul':
            result = num1 * num2
        elif operation == 'div':
            if num2 != 0:
                result = num1 / num2
            else:
                result = 'Ошибка: деление на ноль!'
    
    return render(request, 'math_app/calculator.html', {'result': result})

# Извлечение корня
def sqrt_view(request):
    result = None
    error = None
    
    if request.method == 'POST':
        num = float(request.POST['num'])
        
        if num >= 0:
            result = num ** 0.5  # это и есть корень
        else:
            error = 'Нельзя извлечь корень из отрицательного числа!'
    
    return render(request, 'math_app/sqrt.html', {'result': result, 'error': error})

# Квадратное уравнение
def quadratic(request):
    result = None
    discriminant = None
    x1 = None
    x2 = None

    if request.method == 'POST':
        a = float(request.POST['a'])
        b = float(request.POST['b'])
        c = float(request.POST['c'])

        discriminant = b**2 - 4*a*c

        if discriminant > 0:
            x1 = (-b + discriminant**0.5) / (2*a)
            x2 = (-b - discriminant**0.5) / (2*a)
            result = True
        elif discriminant == 0:
            x1 = -b / (2*a)
            result = True
        else:
            result = True  # покажем блок с ошибкой

    return render(request, 'math_app/quadratic.html', {
        'result': result,
        'discriminant': discriminant,
        'x1': x1,
        'x2': x2,
    })