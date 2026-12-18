from flask import Flask, jsonify

app = Flask("MySite")


@app.route('/todos', methods=['GET'])
def get_todos():
    return jsonify({
        "todos": [
            {
                "label": "Buy groceries",
                "done": False
            }
        ]
    })

if __name__ == 'myapp':
    app.run(host='0.0.0.0', port=3000, debug=True)