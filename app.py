import random
from flask import Flask, render_template, request

app = Flask(__name__)

# پایتون در شروع کار یک عدد تصادفی بین ۱ تا ۱۰ انتخاب می‌کند
secret_number = random.randint(1, 10)


@app.route('/', methods=['GET', 'POST'])
def play():
    global secret_number
    message = "یک عدد بین ۱ تا ۱۰ حدس بزن و دکمه را بزن!"

    # وقتی کاربر دکمه "حدس بزن" را در HTML فشار می‌دهد:
    if request.method == 'POST':
        # عدد وارد شده توسط کاربر را از HTML می‌گیریم و به عدد صحیح تبدیل می‌کنیم
        guess = int(request.form['user_guess'])

        # مقایسه عدد کاربر با عدد تصادفی پایتون
        if guess < secret_number:
            message = f"عدد {guess} خیلی کوچیکه! یه عدد بزرگتر بگو. ⬆️"
        elif guess > secret_number:
            message = f"عدد {guess} خیلی بزرگه! یه عدد کوچکتر بگو. ⬇️"
        else:
            message = "آفرین! درست حدس زدی! 🎉 (یک عدد جدید ساخته شد)"
            secret_number = random.randint(1, 10)  # بازی را ریست میکنیم

    # پیام نهایی را می‌فرستیم داخل قالب HTML تا به کاربر نشان داده شود
    return render_template('index.html', message=message)


if __name__ == '__main__':
    app.run(debug=True)
