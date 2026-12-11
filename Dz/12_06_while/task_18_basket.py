shoot_value = -1
point_true = 0
point_false = 0
streak_shoot_true = 0
streak_shoot_false = 0
max_streak = 0
num_streak_team = 0
num_win_team = 0

while shoot_value != 0:

    if shoot_value != 0:
        shoot_value = int(input())

        if shoot_value > 0:
            point_true += shoot_value
            streak_shoot_true += 1
            streak_shoot_false = 0
            if streak_shoot_true > max_streak:
                max_streak = streak_shoot_true
                num_streak_team = 1
        elif shoot_value < 0:
            shoot_value *= -1  # отриц в положит
            point_false += shoot_value
            streak_shoot_false += 1
            streak_shoot_true = 0
            if streak_shoot_false > max_streak:
                max_streak = streak_shoot_false
                num_streak_team = 2


if point_true > point_false:
    num_win_team = 1
elif point_false > point_true:
    num_win_team = 2
else:
    num_win_team = 0

print(f"{point_true}:{point_false}")

print(f"{num_win_team}")

print(f"{max_streak}:{num_streak_team}")
