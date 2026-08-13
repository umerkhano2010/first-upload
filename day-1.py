print ('-----------------------')
print ('        PSL       ')
print ('-----------------------')
team1 = 'pakistan'
team2 = 'india'
run1 = 150 
wickets1 = 5
run2 = 120
wicket2 = 4
overs = 20
print ('cricket scorecard')
print ('------------------------')
print (team1, 'score:', run1, '/', wickets1)
print ('overs:', overs)
print (team2, 'score:', run2, '/', wicket2)
print ('overs:', overs)
if run1 > run2:
    print ('pakistan wins')
elif run2 > run1:
    print ('india wins')
else:
    print ('match draw')