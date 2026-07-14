'''
Understand:
    1. changes -> list of actions to be done
    2. Returning -> list of IDs that are scheduled after the changes made

Matching:
    1. Use stacks
    2.

Planning: 
    1. getting the ID by getting last letter of the Schedule action string
    2. for Schedule, append the ID to the (1st)stack
    3. for Cancel, pop the ID and keep it in another (2nd)stack
    4. for Reschedule, you pop off the 2nd stack and store it to the 1st stack

Implementation:
'''
def manage_stage_changes(changes):
    schedule = []
    cancel = []
    if not changes:
        return "No actions specified"
    
    for action in changes:
        
        if action == "Cancel":
            if not schedule:
                return "No events to cancel"
            cancel.append(schedule.pop())

        elif action == "Reschedule":
            if not cancel:
                return "No canceled events to reschedule"
            schedule.append(cancel.pop())
        else:
            schedule.append(action[-1])
        
    return schedule
    

print(manage_stage_changes(["Schedule A", "Schedule B", "Cancel", "Schedule C", "Reschedule", "Schedule D"]))  
print(manage_stage_changes(["Schedule A", "Cancel", "Schedule B", "Cancel", "Reschedule", "Cancel"])) 
print(manage_stage_changes(["Schedule X", "Schedule Y", "Cancel", "Cancel", "Schedule Z"]))

'''
Review:
Time complexity: O(n)
Space complecity: O(n)

Edge Cases

'''