```python
# Define a function named spam
def spam():
    # Call another function named bacon
    bacon()

# Define a function named bacon
def bacon():
    # Raise an exception with a specific error message
    raise Exception('This is the error message.')

# Call the spam function
spam()
```