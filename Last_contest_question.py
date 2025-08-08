#Take user input
# Make sure don't write any thing inside the input as i will get wrong answer
string_input  = input()
#sort string making sure all similar letters beside each other
string_input =  sorted(string_input)
#start counting letters from 1 as i will skip last letter in comparison
count = 1
#enamerate enabeled me to check the current character and the previous one
for i, charc in enumerate(string_input[:-1]):
    #check if the letter repeated skip 
    if string_input[i] == string_input[i+1]:
        continue
    #otherwise increment counter by one
    count +=1
# if distinked letters even safe otherwise fake 
if count %2 == 0:
    print("CHAT WITH HER!")
else:
    print("IGNORE HIM!")
