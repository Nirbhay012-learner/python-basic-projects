#fake news headline generator
import random

subjects=['Sharukh Khan','Virat Kohli','Nirmala Sitaraman','A Mumbai Boy','A group of monkey']
actions=['launches','cancels','dances with','eats','declares','wars on',]
places=['at Red Fort','in Mumabai local train','a plate of samosas','inside parliament','at ganga ghat']

# Randomly choose one from each list
subject = random.choice(subjects)
action = random.choice(actions)
place = random.choice(places)

# Print the generated headline
print(f"The generates fake news headline is : {subject} {action} {place} ")


while True:
    
    userchoice=int(input("Whether you want to generate new headline ? \n 1.Yes \n 2.No \n3.want to give input from your side: \n")).strip().lower()
    match userchoice:
        case 1:

   
           subject = random.choice(subjects)
           action = random.choice(actions)
           place = random.choice(places)
           print(f"Breaking news : {subject} {action} {place}")
        case 2:
           print("HEADLINE GENERATION IS FINISHED ......")
           exit()
        case 3:
            
            user_sub=input("enter your user subject \n")
            subjects.append(user_sub)
            user_action=input("enter your user action \n")
            actions.append(action)
            user_place=input("enter your user place for headline \n")
            places.append(user_place)
            subject = random.choice(subjects)
            action = random.choice(actions)
            place = random.choice(places)
            print(f"{subject} {action} {place}")

    # else:
    #     exit()
print("Thanks for using fake news headline generator .have a fun day")