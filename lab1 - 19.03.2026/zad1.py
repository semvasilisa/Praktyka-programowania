def stringCalculator(numbers):
    if "\n," in numbers or ",\n" in numbers:
        raise ValueError
    if numbers=="":
        return 0
    
    numbers_processed=numbers.replace('\n', ',')
    liczby = numbers_processed.split(',')

    if len(liczby)==0 or liczby=="":
        return 0
    
    total = 0

    for liczba in liczby:
        try:
            total+=int(liczba)
        except:
            raise(ValueError)
    return total 