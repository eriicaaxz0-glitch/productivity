def ask_hours(question):
    while True:
        answer = input(question)

        if not answer.isdigit():
            print(r"""
                へ       
         ૮ > <) 
          / |                                                                                      
     乀(ˍ, ل ل   
That doesn’t look like a number.
Please use digits only.
""")
            continue

        hours = int(answer)

        if hours < 0:
            print(r"""
                へ       
         ૮ > <) 
          / |                                                                                      
     乀(ˍ, ل ل   
That can’t be negative.
How many hours really?
""")
            continue

        return hours


def get_score(hours_studied, hours_slept, hours_phone):
    score = 0

    # study part
    score += hours_studied * 8

    # sleep part
    if 7 <= hours_slept <= 9:
        score += 20
    else:
        score += 5

    # phone part
    if hours_phone > 3:
        score -= 15
    else:
        score += 5

    if score < 0:
        score = 0

    return score


def check_level(score):
    if score >= 70:
        return "good"
    if score >= 40:
        return "ok"
    return "bad"


def run():
    # Greeting with sly cat
    print(r"""
 /\_/\  
( o_o ) Hello! What's your name?
 > ^ <
""")

    user_name = input("Your name: ")
    print(f"\nNice to meet you, {user_name}. Let's see how productive your day was.\n")

    hours_studied = ask_hours("Hours you studied today: ")
    hours_slept = ask_hours("Hours you slept: ")
    hours_phone = ask_hours("Hours on your phone: ")

    productivity_score = get_score(hours_studied, hours_slept, hours_phone)
    day_level = check_level(productivity_score)

    print("\n--- Results ---")
    print(f"{user_name}, your productivity score is: {productivity_score}")
    print(f"Day level: {day_level}")

    # Outro based on score
    if day_level == "good":
        print("Amazing work today! Keep it up!")
    elif day_level == "ok":
        print("Not bad, but you can improve tomorrow.")
    else:
        print("Don't worry. Tomorrow is a new day.")

    # Final cute cat
    print(r"""
 ∧,,,∧
( ̳• · • ̳)
 / づ♡
""")


if __name__ == "__main__":
    run()