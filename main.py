def getElements(arr, n):
  if n==0 or n==1:
    print(-1, -1)
    return
  arr.sort()
  small=arr[1]
  large=arr[-2]
  print("second smallest number", small)
  print("second largest number", large)
if __name__ == "__main__":
  arr = [25, 876, 23, 902, 543]
  n = len(arr)
  getElements(arr, n)
