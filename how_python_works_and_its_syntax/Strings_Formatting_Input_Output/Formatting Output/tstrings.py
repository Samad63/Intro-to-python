''' Template Strings '''

from string.templatelib import Template

user = "<script>alert(1)</script>"
t = t"Hello {user}!" # a template, not str
print(type(t).__name__)
print(t.strings, t.values)