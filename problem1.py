def for_for_all(some_list):
  """
  list -> boolean
  reads a list and returns True if all elements in the list are less than 6 and False otherwise

  >>> for_for_all([1, 5, 3, 4])
  True
  >>> for_for_all([5, 3, 7, 5])
  False
  >>> for_for_all([4, 5, 6, 0])
  False
  >>> for_for_all([2, 4, 5, 1])
  True
  """
  result = True
  for i in some_list:
    if i < 6 == False:
      result = False
    else:
      return result
