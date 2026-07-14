"""
Understand:
Input - An array of tuples. Each tuple will contain 1) a unique integer priority and 2) a name of a performance
Output - The order the performances are processed according to priority level

sorted(array, reverse=true)
"""






def process_performance_requests(requests):
    
    sorted_requests = sorted(requests, reverse=True)
    return [r[1] for r in sorted_requests]



print(process_performance_requests([(3, 'Dance'), (5, 'Music'), (1, 'Drama')]))
print(process_performance_requests([(2, 'Poetry'), (1, 'Magic Show'), (4, 'Concert'), (3, 'Stand-up Comedy')]))
print(process_performance_requests([(1, 'Art Exhibition'), (3, 'Film Screening'), (2, 'Workshop'), (5, 'Keynote Speech'), (4, 'Panel Discussion')]))