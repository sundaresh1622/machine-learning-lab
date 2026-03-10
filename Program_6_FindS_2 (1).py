
# Program 6: Find-S Example 2
data = [['Japan','Honda','Yes'],['Japan','Toyota','Yes'],['USA','Ford','No']]
hypothesis = ['0','0']
for row in data:
    if row[-1]=='Yes':
        for i in range(len(hypothesis)):
            if hypothesis[i]=='0':
                hypothesis[i]=row[i]
            elif hypothesis[i]!=row[i]:
                hypothesis[i]='?'
print("Hypothesis:",hypothesis)
