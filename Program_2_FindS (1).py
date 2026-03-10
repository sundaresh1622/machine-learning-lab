
# Program 2: Find-S Algorithm
data = [['Sunny','Warm','Yes'],['Sunny','Cold','Yes'],['Rainy','Cold','No']]
hypothesis = ['0','0']
for row in data:
    if row[-1]=='Yes':
        for i in range(len(hypothesis)):
            if hypothesis[i]=='0':
                hypothesis[i]=row[i]
            elif hypothesis[i]!=row[i]:
                hypothesis[i]='?'
print("Hypothesis:",hypothesis)
