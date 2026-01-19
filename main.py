
# this function takes in n (the number to convert) and base (the base of that number) to convert into base 10
def toBaseTen(n, base):
    n_rev = n.split("-")[::-1] if "-" in n else n[::-1]  # reversed value of n, either split into a list if input uses dashes or left as a string
    result = 0  # empty results value to add to
    for i in range(len(n_rev)):  # loops through the reversed n list/string
        term = n_rev[i]  # assigns the selected character to a "term" variable
        if len(term) == 0:  # checks if the terms contains any characters
            return "Digit does not contain any characters"  # error message
        digit = 0  # empty digit value to add to
        try:  # if there are no letters
            digit = int(term)  # trys to converts the currect digit into an integer (fails if non-numeric characters are present)
        except:  # if there are letters
            try:  # if the "ord" conversion works
                digit = ord(term) - 65 + 10  # converts the ascii value to the corresponding number value using ascii. A is 65 so 65 is subtracted and we want A to represent 10 not 0 so 10 is added
                if not (10 <= digit <= 35):  # if the converted digit value is not between 10 and 35 (indicating it is not a capitol letter)
                    return "Invalid characters present. Only use - to seperate digits or capital letters to represent digits larger than 9. Don't use alphabet notation for bases larger than 36."  # error message
            except:  # if the "ord" conversion fails
                return "Invalid characters present. Only use - to seperate digits or capital letters to represent digits larger than 9. Don't use alphabet notation for bases larger than 36."  # error message
        if digit >= base:  # checks if the value of the digit is larger than the value of the base (impossible number)
            return "The digit " + term + " is not valid in base " + str(base)  # error message
        result += digit * (base**i)  # the conversion from the current digit to base ten is added to the result value
    #print(str(result) + " base 10")  # for testing that base 10 is correct
    return result  # returns the result in base ten
# this function takes in n (the number to convert) and old_base (the original base of that number) to convert into new_base
# takes in the boolean letters to determine if the new base will be written with letters to represent large digits or dashes to seperate digits
def baseToBase(n, old_base, new_base, letters):
    base_ten = toBaseTen(n, old_base)  # used the baseTen function to convert n to base ten
    if type(base_ten) != int:  #error case if base_ten conversion failed
        return base_ten  # error message returned from the toBaseTen function
    result_list = []  # empty results list to add to
    while base_ten > 0:  # while loop that checks if base_ten is greater than ten (will determine if the last digit has been reached)
        remainder = str(base_ten % new_base)  # calculates the remainders of base_ten and new_base
        if len(remainder) > 1 and letters:  # checks if remainders is multi digit and if letters are being used (meaning remainder needs to be converted into a letter)
            if (65+int(remainder)-10) > 90:  #can this be converted to a letter
                return n + " base " + str(old_base) + " can't be represented in letter notation in base " + str(new_base)  # error
            remainder = chr(65+int(remainder)-10)  # reverse of the pervious ascii calculation (add 65 and subtract ten for the correseponding decimal code), converts that decimal code to a letter
        result_list.append(remainder)  # adds the remainder to the result list
        base_ten //= new_base  # sets base_ten equal to itself divided by new base rounded to an integer (moving on to the next digit)
    addon = " base " + str(new_base)  # addon text for the print statement
    if len(result_list) == 0:  # accounts for a zero input
        return "0" + addon  # returns 0 plus the addon text including the new base
    return "".join(result_list[::-1]) + addon if letters else "-".join(result_list[::-1]) + addon  # results list is joined with empty characters or dashes depending on the output format
# base 10: 44, base 2: 101100
print(baseToBase("54",8,2,True))
print()
# base 10: 2852, base 20: 72C
print(baseToBase("CA2",15,20,True))
print()
# base 10: 2852, base 20: 7-2-12
print(baseToBase("CA2",15,20,False))
print()
# base 10: 5150007, base 600: 14-183-207
print(baseToBase("20-300-7",500,600,False))
print()
# zeros
print(baseToBase("0",900,800,True))
print()
# 2 notation error
print(baseToBase("20-300-7A",500,600,False))
print()
# end dash error
print(baseToBase("20-300-",500,600,False))
print()
# multi-dash eror
print(baseToBase("20--300",500,600,False))
print()
# incorrect character error
print(baseToBase("5%H",30,20,True))
print()
# impossible digit in base error
print(baseToBase("5A62",9,20,True))
print()
# wrong notation error
print(baseToBase("550-45-700",900,800,True))
print()
