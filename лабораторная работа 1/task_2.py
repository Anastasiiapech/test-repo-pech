# TODO Найдите количество книг, которое можно разместить на дискете

inf_v = 1.44 # мб
pages = 100
strok = 50
symbols = 25
one_symbol = 4 # б
Mb = 1024**2
book = one_symbol * symbols * strok * pages / Mb
count_of_books = int(inf_v // book)

print("Количество книг, помещающихся на дискету:", count_of_books)
