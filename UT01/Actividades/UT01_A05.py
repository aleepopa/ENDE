"""Indica el tipo de cada valor"""
#       17 (int)
#       -3.0 (float)
#       "17" (str)
#       'False' (str)
#       False (bool)
#       None (NoneType)
#       1e3 (complex)
#       "" (str)
#       0 (int)
#       2_500 (int)

"""Predice el tipo del resultado de cada expresión, o si produce un error."""
#        7 + 2----(int)
#        7 + 2.0----(float)
#        8 / 2----(int)
#       "7" + "2"----(str)
#        3 * 1.5----(float)
#        True + 1----(int)
#       "7" + 2----(error)

"""Muestra el tipo de un valor de cada tipo básico."""

print(type(7+2)) #<class "int">
print(type(7 + 2.0)) #<class "float">
print(type(8 / 2)) #<class "float">
print(type("7" + "2")) #<class "str">
print(type(3 * 1.5)) #<class "float">
print(type(True + 1)) #<class "int">
print(type("7" + 2)) #error
    #print(type("7" + 2))
    #TypeError: can only concatenate str (not "int") to str)