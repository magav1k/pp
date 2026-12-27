scores = [25, 50, 95, 10, 110, 75, 100]
new_scores=[]
for i in range(len(scores)):
    if scores[i]>=50 and scores[i]<=100:
        new_scores.append(scores[i])
print(new_scores)        