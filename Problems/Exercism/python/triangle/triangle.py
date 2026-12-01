def is_valid(sides):
  sides.sort()
  return sides[0] + sides[1] > sides[2]


def equilateral(sides):
  return is_valid(sides) and len(set(sides)) == 1


def isosceles(sides):
  return is_valid(sides) and len(set(sides)) <= 2


def scalene(sides):
  return is_valid(sides) and len(set(sides)) == 3
