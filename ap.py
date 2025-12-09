HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <title>Text Classification Demo</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f3f4f6;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }

        .container {
            background: white;
            padding: 30px 40px;
            border-radius: 15px;
            box-shadow: 0 6px 18px rgba(0,0,0,0.1);
            text-align: center;
            width: 420px;
        }

        h2 {
            margin-top: 0;
            color: #333;
        }

        input[type="text"] {
            width: 95%;
            padding: 12px;
            border-radius: 8px;
            border: 1px solid #ccc;
            margin-bottom: 20px;
            font-size: 15px;
        }

        select {
            width: 100%;
            padding: 12px;
            border-radius: 8px;
            border: 1px solid #aaa;
            margin-bottom: 20px;
            font-size: 15px;
        }

        button {
            width: 100%;
            padding: 12px;
            font-size: 16px;
            color: white;
            background: #2563eb;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            transition: 0.25s;
        }

        button:hover {
            background: #1d4ed8;
            transform: scale(1.03);
        }

        .result {
            margin-top: 25px;
            padding: 12px;
            background: #e0f2fe;
            border-radius: 8px;
            color: #0c4a6e;
            font-weight: bold;
        }
    </style>
</head>

<body>
    <div class="container">
        <h2>🚀 Text Classification Demo</h2>

        <form action="/predict" method="POST">
            <input type="text" name="text" placeholder="Nhập câu cần phân tích...">

            <select name="model">
                <option value="nb">Naive Bayes</option>
                <option value="logreg">Logistic Regression</option>
                <option value="softmax">Softmax Regression</option>
                <option value="rf">Random Forest</option>
            </select>

            <button type="submit">Dự đoán</button>
        </form>
    </div>
</body>
</html>
"""

