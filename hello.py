# from flask import Flask
#
# app = Flask(__name__)#it just describing which file is running
#
# @app.route("/")
# def hello_world():
#     return "<p>Hello, World!</p>"
import time


#function inside another function
# def outer_func():
#     print("I'm outer")
#
#     def nested_func():
#         print("I'm inner")
#     nested_func()#if it is not written then output will be "I'm outer" only
#
# outer_func()

#functions can be returned from other functions
# def outer_func():
#     print("I'm outer")
#
#     def nested_func():
#         print("I'm inner")
#
#     return nested_func
#
# inner_func=outer_func()
# inner_func()

#Python decorator function is a way to adds or changes the behavior of another function without modifying its code.
def delay_decorator(function):
    def wrapper_func():
        time.sleep(2)
        function()
    return wrapper_func

@delay_decorator#@ is used to add decorator to below function
def say_hello():
    print("hello")

@delay_decorator
def say_bye():
    print("bye")

def say_greeting():
    print("How are you?")

say_hello()
say_greeting()
#or
decorated_function = delay_decorator(say_greeting)
decorated_function()