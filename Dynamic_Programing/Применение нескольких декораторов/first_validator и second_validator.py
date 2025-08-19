def header_h1(func):
    def inner(*args, **kwargs):
        result = func(*args, **kwargs)
        return f'<h1>{result}</h1>'
    return inner


def table(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return f'<table>{result}</table>'
    return wrapper


@header_h1
@table
def say_hello_to(name, surname):
    return f'Hello {name} {surname}'


print(say_hello_to('gennadi', 'LOSKOV'))