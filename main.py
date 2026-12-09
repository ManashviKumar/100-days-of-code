from flask import Flask

app = Flask(__name__)

@app.route('/')#work with url path
def hello_world():#if you want to add html tag or css you can by inserting it in return
    return '<h1 style="text-align:center">Hello World!</h1>'\
           '<p>This is paragraph</p>'

#different route using the app.route decorator
@app.route("/bye")
def bye():
    return 'Bye!'

#creating variable path and converting the path to specified datatype
@app.route("/username/<name>")
def greet(name,number):
    return f'Hello there {name},you are {number}years old!'

if __name__ == '__main__':
    #run the app in debug mode to auto reload page
    app.run(debug=True)