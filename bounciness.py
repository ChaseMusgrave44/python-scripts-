heightDrop = int(input("Enter the height you are dropping your ball from: "))
bounceHeight = int(input("Enter how high your ball bounced: "))
numberBounces = int(input("Enter the number of bounces for your ball: "))
bounceIndex = bounceHeight / heightDrop

totalDistance = 0

while numberBounces > 0:
        totalDistance = totalDistance + heightDrop # add falling distance to distance
        heightDrop = heightDrop * bounceIndex # calculate new height
        totalDistance = totalDistance + heightDrop # add bounceback distance to distance

        #decrementing the bounces
        numberBounces -= 1

        #display the result

print("The bounciness of your ball is", bounceIndex)
print("The total distance traveled by your ball is", totalDistance)