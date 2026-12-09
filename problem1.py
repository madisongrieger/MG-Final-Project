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
def for_for_some(some_list):
  """
  list -> boolean
  reads a list and returns True if at least one element in the list is less than 6 and False otherwise

  >>> for_for_some([7, 8, 7, 9])
  False
  >>> for_for_some([7, 2, 5, 8])
  True
  >>> for_for_some([3, 6, 9, 2])
  True
  >>> for_for_some([9, 7, 11, 10])
  False
  """
  result = False
  for i in some_list:
    if i < 6:
      result = True
  return result    
