def grade(score):
    """Return a letter grade for a numeric score."""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >=70:
        return "C"
    elif score >= 50:
        return "D"
    else:
        return "F"
    

def average(scores):
    """Return the average of a list of scores."""
    total = 0
    for score  in scores:
            total += score 
    return  total/ len(scores)


def main():
    names = []
    scores = []
    for _ in range(3):
        name = input("What is the name ? ")
        student_score = int(input("what is the score ? "))
        names.append(name)
        scores.append(student_score)



    for i in range(3):
        print(f"{names[i]}: {scores[i]} -> {grade(scores[i])}")


    print(f"Average: {average(scores):.2f}")      



    best = scores[0]
    for score in (scores):
        if score > best:
                best = score

    top_index = (scores.index(best))
    print(f"Top: {names[top_index]} ({best})")     
        

if __name__ == "__main__":
    main()
     



