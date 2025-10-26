from flask import Flask, render_template, request, jsonify
import datetime
import os

app = Flask(__name__)

# 这里放入你原来的Python代码
def my_python_program(input_data=None):
    """
    替换成你自己的Python程序
    这个函数应该返回字符串结果
    """
    # 示例：计算斐波那契数列
    def fibonacci(n):
        if n <= 1:
            return n
        a, b = 0, 1
        for i in range(n-1):
            a, b = b, a + b
        return b

    result = "=== Python程序运行结果 ===\n\n"

    if input_data:
        try:
            n = int(input_data)
            fib_result = fibonacci(n)
            result += f"斐波那契数列第{n}项是: {fib_result}\n"
        except ValueError:
            result += f"你输入了: '{input_data}'\n"
    else:
        result += "没有输入参数，使用默认值\n"
        fib_result = fibonacci(10)
        result += f"斐波那契数列第10项是: {fib_result}\n"

    result += f"\n程序运行时间: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    result += "状态: ✅ 运行成功！"

    return result

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/run', methods=['POST'])
def run_program():
    user_input = request.form.get('input', '')

    try:
        # 调用你的Python程序
        result = my_python_program(user_input)
        return jsonify({
            'success': True,
            'result': result
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'result': f'错误: {str(e)}'
        })

if __name__ == '__main__':
    # 获取环境变量中的端口，默认为5000
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)