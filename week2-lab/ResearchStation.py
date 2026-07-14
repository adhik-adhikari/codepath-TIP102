"""
Understand: 
Input: two strings 
Output: integer number showing difference and total time took 

Plan: 
1. Insert all charcters from station_layout to a dictionary, with character as key and index as value
2. Go through observations
2.1 If charcter in observation is in station_layout dictionary, add it to the result and index difference

"""
def navigate_research_station(station_layout, observations):
    hashset = {}
    indx = 0
    result = 0
    prev_indx = 0
  
    for ch in station_layout:
        hashset[ch] = indx
        indx += 1
    
    for ch in observations:
        if ch in hashset:
            result = result + abs(hashset[ch] - prev_indx)
            prev_indx = hashset[ch]
    
    return result

station_layout1 = "pqrstuvwxyzabcdefghijklmno"
observations1 = "wildlife"

station_layout2 = "abcdefghijklmnopqrstuvwxyz"
observations2 = "cba"

print(navigate_research_station(station_layout1, observations1))  
print(navigate_research_station(station_layout2, observations2))

""""
It was great working with you guys!!!! Byeeee - Rishita

"""
