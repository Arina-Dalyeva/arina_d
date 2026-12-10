import random


def chislo_pi():
    точек_внутри = 0
    точек_всего = 0
    for i in range(10000000):
        x = random.uniform(0.0, 1.0)
        y = random.uniform(0.0,1.0)
        точек_всего += 1
        if x*x + y*y <= 1:
            точек_внутри += 1
    return 4*(точек_внутри/точек_всего)


print(chislo_pi())