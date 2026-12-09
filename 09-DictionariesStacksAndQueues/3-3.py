import queue

expression1 = "[(2+3)*4+5]/6-{(7*8)+[4]}" # brackets ok
expression2 = "[(2+3]/4)"                 # brackets not correct
expression3 = "(2-3*4+(5/6)"              # brackets not correct

def brackets_ok(expression):
   brackets = queue.LifoQueue()
   for char in expression:
       if char in "([{":
           brackets.put(char)
       elif char in ")]}":
           if brackets.empty():
                return False
           top = brackets.get()
           if (top == '(' and char != ')') or (top == '[' and char != ']') or (top == '{' and char != '}'):
                return False
           else:
               return True
             #True if brackets in expression are ok of False otherwise

print(brackets_ok(expression1))
print(brackets_ok(expression2))
print(brackets_ok(expression3))