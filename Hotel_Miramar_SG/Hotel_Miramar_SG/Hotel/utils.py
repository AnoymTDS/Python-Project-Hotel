# functions for generating ids
import random
from .models import Room

def presidential_room_ids():
    prefix = 'PRSUID-'
    # for x in range(3):
    #     prefix += str(random.randrange(0,4)) 
    i = 0
    while i < 15:
       
        i += 1
        # prefix += str(i)
        # print(prefix)
        presidential_id = f"{prefix}{i}" 
        print(presidential_id)
    return presidential_id
        

# print(presidential_room__ids())
presidential_room_ids()


