import pandas as pd
player_list = [['m.s dhoni',36,75,656466577],
                ['virat kohli',34,89,987654321],    
                ['rohit sharma',33,65,123456789],
                ['jasprit bumrah',27,45,987123654],
                ['hardik pandya',26,55,456789123]]
d= pd.DataFrame(player_list,columns=['Player Name','Age','Matches','Contact Number'])
print(d)
