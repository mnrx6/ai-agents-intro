# Topic
Python decorators

## Simple Explanation  
Decorators are a way to add extra features to functions without changing their code. They run before a function executes and can add things like logging, timing, or validation—like putting a special "label" on a function to make it do extra work automatically.

## Key Concepts  
- **Functions**: Code blocks that perform specific tasks (e.g., `say_hello()` prints "Hello").  
- **Decorators**: Special functions that wrap other functions to add extra steps (e.g., printing "Before" and "After").  
- **@syntax**: The `@` symbol used to attach a decorator to a function (e.g., `@print_before_after`).  
- **Behavior modification**: Adding features without editing the original function's code.

## Example  
Here's a simple decorator that prints "Before" and "After" when a function is called:

```python
def print_before_after(func):
    def wrapper():
        print("Before function call")
        func()
        print("After function call")
    return wrapper

@print_before_after
def say_hello():
    print("Hello")

say_hello()
```

**Output**:  
```
Before function call
Hello
After function call
```


## Practice Exercise
Create a decorator that prints the name of the function and the arguments it receives when called. Apply this decorator to a function that takes two integers and returns their sum.

### Expected Input
Two integers (e.g., `3` and `5`).

### Expected Output
```
Function called with arguments: 3, 5
Sum: 8
```

### Hints
1. Use `*args` and `**kwargs` to capture the function's arguments.
2. Remember to call the original function within the wrapper.


## Common Mistakes
1. Confusing the `@` syntax with a regular function call or comment
2. Not handling `*args` and `**kwargs` in the wrapper function
3. Forgetting to call the original function inside the wrapper
4. Misunderstanding that decorators return a function (the wrapper) rather than a value
5. Trying to use the decorator without the `@` syntax (e.g., by directly calling the decorator function)

## Review Comments
The draft is generally clear and accurate for beginners but requires minor clarification for the practice exercise. 

Specifically:
- The expected output description contains a typo: `3, ` should be `3, 5` (with space after comma)
- The draft doesn't explicitly state that the wrapper function must accept `*args` and `**kwargs` to handle arguments from the original function - this is critical for the exercise
- Consider adding a brief note about why we need `*args`/`**kwargs` in the practice section: "The wrapper must capture all arguments using `*args` and `**kwargs` to work with functions that have multiple parameters"

Recommendation: Minor revision required to fix the output description and clarify argument handling.

## Final Summary
Python decorators add functionality to functions without modifying their code by wrapping them in a special function. Key lessons include understanding the `@` syntax as a shorthand for applying decorators, the role of the wrapper function in executing before/after the original function, and the critical need for `*args`/`**kwargs` to handle arguments when creating flexible decorators.
